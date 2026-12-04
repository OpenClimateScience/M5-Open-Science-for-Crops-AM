"""Rebuild the Amharic notebooks from the translation files and validate them.
usage: python translation/build.py"""
import json, subprocess, sys, pathlib
here = pathlib.Path(__file__).resolve().parent
root = here.parent
ok = True
for name, p in json.load(open(here / 'manifest.json', encoding='utf-8')).items():
    en, am = here / p['en'], root / p['am']
    for step in (['apply', en, here / f'{name}.am.txt', am], ['validate', en, am]):
        r = subprocess.run([sys.executable, str(here / 'nbseg.py'), *map(str, step)], capture_output=True, text=True)
        lines = (r.stdout + r.stderr).strip().splitlines()
        print('\n'.join(lines if r.returncode else lines[-1:]))
        ok &= r.returncode == 0
sys.exit(0 if ok else 1)
