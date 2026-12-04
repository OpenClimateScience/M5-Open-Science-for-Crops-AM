"""Extract / apply / validate translatable segments of Jupyter notebooks.

Only prose is translated: markdown cells and Python comments in code cells.
Code, outputs, metadata, attachments and cell order are never touched.

Segment file format (UTF-8 text):
    <<<SEG c3 markdown>>>
    ...markdown text...
    <<<SEG c5.L2.C4 comment>>>
    # comment text

usage:
    python nbseg.py extract  NOTEBOOK  OUT.en.txt
    python nbseg.py apply    NOTEBOOK  IN.am.txt  OUT_NOTEBOOK
    python nbseg.py validate NOTEBOOK_EN  NOTEBOOK_AM      (exit 1 on errors)
"""
import io, json, re, sys, tokenize
from collections import Counter

SEG_RE = re.compile(r'^<<<SEG (\S+) (markdown|comment)>>>\n', re.M)
GEEZ = re.compile(r'[ሀ-᎟ⶀ-⷟꬀-꬯]')
SKIP_COMMENT = re.compile(r'^#\s*(%%|!|-\*-|type:|noqa|pragma)|^#!')


def src(cell):
    s = cell.get('source', '')
    return ''.join(s) if isinstance(s, list) else s


def to_lines(text):
    return text.splitlines(keepends=True)


def comments(code, keep_all=False):
    """Return [(line_no(1-based), col, text)] for comment tokens in a code cell.
    keep_all=False keeps only translatable English comments; True returns every comment."""
    lines = code.splitlines(keepends=True)
    masked = ''.join(' ' * (len(l) - 1) + '\n' if l.lstrip().startswith(('%', '!')) else l for l in lines)
    if not masked.endswith('\n'):
        masked += '\n'
    out = []
    try:
        for tok in tokenize.generate_tokens(io.StringIO(masked).readline):
            if tok.type == tokenize.COMMENT:
                out.append((tok.start[0], tok.start[1], tok.string))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        out = []
        for i, l in enumerate(lines, 1):
            s = l.lstrip()
            if s.startswith('#'):
                out.append((i, len(l) - len(s), l.rstrip('\n')))
    if keep_all:
        return out
    keep = []
    for ln, col, text in out:
        body = text.lstrip('#').strip()
        if not body or SKIP_COMMENT.match(text) or not re.search(r'[A-Za-z]{2,}', body):
            continue
        keep.append((ln, col, text))
    return keep


def extract(nb_path, out_path):
    nb = json.load(open(nb_path, encoding='utf-8'))
    parts = []
    for i, c in enumerate(nb['cells']):
        if c['cell_type'] == 'markdown':
            t = src(c)
            if t.strip():
                parts.append(f'<<<SEG c{i} markdown>>>\n{t.rstrip()}\n')
        elif c['cell_type'] == 'code':
            for ln, col, text in comments(src(c)):
                parts.append(f'<<<SEG c{i}.L{ln}.C{col} comment>>>\n{text}\n')
    open(out_path, 'w', encoding='utf-8', newline='\n').write(''.join(parts))
    print(f'{nb_path}: {len(parts)} segments -> {out_path}')


EN_BLOCK = re.compile(r'\A<!-- EN\n.*?\n-->\n', re.S)   # English reference block in bilingual review files

MODULE_REPOS = ('M1-Open-Climate-Data', 'M2-Computational-Climate-Science', 'M3-Open-Science-for-Water-Resources',
                'M4-Open-Science-for-Soil-Health', 'M5-Open-Science-for-Crops')
LINK_RE = re.compile(r'(github\.com/OpenClimateScience/)(' + '|'.join(MODULE_REPOS) + r')(?![\w-])((?:/(?:blob|tree)/main/[^\s)"\'>]*)?)')


def am_links(text):
    """Point links at the Amharic (-AM) module repos and _AM notebooks."""
    def sub(m):
        path = m.group(3)
        if path.endswith('.ipynb'):
            path = path[:-6] + '_AM.ipynb'
        return m.group(1) + m.group(2) + '-AM' + path
    return LINK_RE.sub(sub, text)


def parse_segments(path):
    text = open(path, encoding='utf-8').read().replace('\r\n', '\n')
    ms = list(SEG_RE.finditer(text))
    segs = {}
    for k, m in enumerate(ms):
        end = ms[k + 1].start() if k + 1 < len(ms) else len(text)
        body = EN_BLOCK.sub('', text[m.end():end], count=1)
        segs[m.group(1)] = (m.group(2), body.rstrip('\n'))
    return segs


def slug(heading):
    """Jupyter-style anchor: rendered heading text with spaces turned into '-'."""
    text = re.sub(r'`([^`]*)`', r'\1', heading)
    text = re.sub(r'(\*\*|__|\*|_)(.+?)\1', r'\2', text)
    return text.strip().replace(' ', '-')


def apply(nb_path, am_path, out_path):
    nb = json.load(open(nb_path, encoding='utf-8'))
    segs = parse_segments(am_path)
    en_ids = set()
    # anchors used by internal links, so translated headings keep working
    all_md = '\n'.join(src(c) for c in nb['cells'] if c['cell_type'] == 'markdown')
    anchors = set(re.findall(r'\]\(#([^)\s]+)\)', all_md))
    for i, c in enumerate(nb['cells']):
        if c['cell_type'] == 'markdown' and src(c).strip():
            en_ids.add(f'c{i}')
            if f'c{i}' in segs:
                new = segs[f'c{i}'][1]
                for line in to_lines(src(c)):
                    m = re.match(r'#+\s+(.*)', line)
                    if m and slug(m.group(1)) in anchors and f'id="{slug(m.group(1))}"' not in new:
                        new = f'<a id="{slug(m.group(1))}"></a>\n\n' + new
                c['source'] = to_lines(am_links(new))
        elif c['cell_type'] == 'code':
            lines = to_lines(src(c))
            for ln, col, text in sorted(comments(src(c)), reverse=True):
                sid = f'c{i}.L{ln}.C{col}'
                en_ids.add(sid)
                if sid in segs:
                    am = segs[sid][1].strip('\n')
                    if '\n' in am:
                        raise SystemExit(f'{sid}: comment translation must be one line')
                    if not am.lstrip().startswith('#'):
                        am = '# ' + am
                    old = lines[ln - 1]
                    nl = '\n' if old.endswith('\n') else ''
                    lines[ln - 1] = old[:col] + am.strip() + nl
            c['source'] = lines
    missing = sorted(en_ids - set(segs), key=str)
    extra = sorted(set(segs) - en_ids, key=str)
    json.dump(nb, open(out_path, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    open(out_path, 'a', encoding='utf-8', newline='\n').write('\n')
    print(f'{out_path}: applied {len(set(segs) & en_ids)}/{len(en_ids)} segments'
          + (f'; MISSING {missing}' if missing else '') + (f'; UNKNOWN {extra}' if extra else ''))
    return not missing and not extra


def md_invariants(t):
    t = am_links(re.sub(r'<a id="[^"]*"></a>\s*', '', t))
    fences = re.findall(r'```.*?```', t, re.S)
    t2 = re.sub(r'```.*?```', '', t, flags=re.S)
    return {
        'link targets': Counter(re.findall(r'\]\(\s*([^)\s]+)', t2)),
        'html src/href': Counter(re.findall(r'(?:src|href)\s*=\s*["\']([^"\']+)', t2)),
        'inline code': Counter(re.findall(r'`[^`\n]+`', t2)),
        'math': Counter(re.findall(r'\$\$.*?\$\$|\$[^$\n]+\$', t2, re.S)),
        'code blocks': Counter(fences),
        'images': Counter([len(re.findall(r'!\[', t2)) + len(re.findall(r'<img', t2))]),
    }


def strip_comments(code):
    lines = to_lines(code)
    for ln, col, _ in comments(code, keep_all=True):
        lines[ln - 1] = lines[ln - 1][:col].rstrip() + '\n'
    return ''.join(lines)


def validate(en_path, am_path):
    en = json.load(open(en_path, encoding='utf-8'))
    am = json.load(open(am_path, encoding='utf-8'))
    errs, warns = [], []
    if len(en['cells']) != len(am['cells']):
        errs.append(f'cell count {len(en["cells"])} != {len(am["cells"])}')
    for i, (a, b) in enumerate(zip(en['cells'], am['cells'])):
        if a['cell_type'] != b['cell_type']:
            errs.append(f'c{i}: cell type changed'); continue
        if a.get('outputs') != b.get('outputs') or a.get('attachments') != b.get('attachments'):
            errs.append(f'c{i}: outputs/attachments changed')
        if a['cell_type'] == 'code':
            if strip_comments(src(a)) != strip_comments(src(b)):
                errs.append(f'c{i}: CODE changed (only comments may change)')
            for ln, col, text in comments(src(b)):
                if len(text) > 4 and not GEEZ.search(text) and len(text.split()) > 3:
                    warns.append(f'c{i}.L{ln}: comment not translated: {text[:60]}')
        elif a['cell_type'] == 'markdown':
            ia, ib = md_invariants(src(a)), md_invariants(src(b))
            for k in ia:
                if ia[k] != ib[k]:
                    diff = (ia[k] - ib[k]) + (ib[k] - ia[k])
                    errs.append(f'c{i}: {k} differ: {list(diff)[:4]}')
            words = len(re.findall(r'[A-Za-z]{3,}', re.sub(r'`[^`]*`|\(http[^)]*\)|```.*?```', '', src(a), flags=re.S)))
            if words > 6 and len(GEEZ.findall(src(b))) < 5:
                warns.append(f'c{i}: markdown looks untranslated')
            if src(a).count('\n#') + src(a).startswith('#') != src(b).count('\n#') + src(b).startswith('#'):
                warns.append(f'c{i}: number of heading lines differs')
    for e in errs: print('ERROR  ', e)
    for w in warns: print('WARN   ', w)
    print(f'{am_path}: {len(errs)} errors, {len(warns)} warnings')
    return not errs


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'extract': extract(sys.argv[2], sys.argv[3])
    elif cmd == 'apply': sys.exit(0 if apply(*sys.argv[2:5]) else 1)
    elif cmd == 'validate': sys.exit(0 if validate(sys.argv[2], sys.argv[3]) else 1)
    else: sys.exit(__doc__)
