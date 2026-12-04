# Reviewing the Amharic translation / የአማርኛ ትርጉሙን መገምገም

Every notebook in this repository is built from one plain-text file in this folder:
`translation/<notebook>.am.txt`. **Please review and edit these `.am.txt` files, not the `.ipynb` notebooks.**

Inside each file, every passage looks like this:

```
<<<SEG c2 markdown>>>
<!-- EN
English original (for reference only, never published)
-->
የአማርኛ ትርጉም … (this is the text that appears in the notebook)
```

- Edit only the Amharic text under each `-->` line.
- Keep the `<<<SEG …>>>` lines and the `<!-- EN … -->` blocks as they are.
- `comment` passages are code comments: keep them on **one line** starting with `#`.
- Keep links `(https://…)`, `inline code`, math `$…$` and anchors `(#…)` exactly as they are.
  Only the visible text in `[text](link)` is translated.

## How to suggest changes in the pull request

1. Open the pull request **"Amharic translation for review"** and go to the **Files changed** tab.
2. Hover over a line in a `translation/*.am.txt` file, click the blue **+**, then click the
   **suggestion** icon (±). Edit the line and click **Start a review** (or **Add review comment**).
3. For larger points (terminology, tone), leave a normal comment.
4. When you are finished, click **Review changes**, then choose **Approve** or **Request changes**.

Accepted suggestions are committed to the translation files. A GitHub Action then rebuilds the
notebooks automatically and checks that no code, links or math were changed.
To see a rendered notebook, open it under `notebooks/` on the pull request branch.

`NOTES_FOR_REVIEWER.md` lists the term choices and doubtful sentences the translators flagged.
Glossary and style rules: `TRANSLATION_BRIEF.md`.

---

**ማጠቃለያ፦** እባክዎ ማስተካከያዎችን በ`translation/*.am.txt` ፋይሎች ላይ ብቻ ያድርጉ። በ`<!-- EN … -->` ውስጥ ያለው
የእንግሊዝኛው ዋና ጽሑፍ ለማነጻጸሪያ ብቻ ነው። ከእያንዳንዱ `-->` በታች ያለውን የአማርኛ ጽሑፍ ያርሙ። በpull request ውስጥ
«Files changed» የሚለውን ክፍል በመክፈት በእያንዳንዱ መስመር ላይ ማስተካከያ (suggestion) መጠቆም ይችላሉ።
