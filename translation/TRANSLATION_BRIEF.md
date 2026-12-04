# Amharic translation brief: Open Climate Science for Agriculture modules

Audience: Ethiopian (and other Amharic-reading) university students, agronomists, and
early-career scientists learning Python and NASA climate/satellite data.
Reviewer: an Ethiopian remote-sensing scientist (native Amharic speaker) will proofread everything,
so write the best Amharic you can. She should mostly be polishing, not rewriting.

## 1. The goal: a real translation, not a machine rendering

- Translate the **meaning**, in natural, fluent Amharic, as a good Ethiopian university lecturer would
  write a lab handout. Restructure sentences into normal Amharic word order (verb last), split long
  English sentences, and merge choppy ones. Avoid word-for-word calques and English sentence shapes.
- Keep every idea, caveat, example and number. **Do not add, summarise or drop content.**
- Register: clear, friendly, formal. Address the learner with the polite plural/imperative
  (ይመልከቱ፣ ያስሉ፣ ይጫኑ, "እርስዎ"). These forms are also gender-neutral. Narrate tutorial steps with "we"
  (እንመለከታለን፣ እናሰላለን), like the English.
- Ethiopic punctuation: ። (full stop), ፣ (comma), ፤ (semicolon), ፦ (colon before a list or explanation).
  Use "?" for questions. Use «…» for quotation marks in prose.
- Use Western digits (1, 2, 2024), keep units as written (mm, °C, km², W/m²), and keep decimal points.
- Dates: Gregorian. Write "2024 (እ.ኤ.አ.)" only where a full date appears in prose. Leave bare years in citations alone.

## 2. Never change (the validator checks these automatically)

- **Code**: in code cells, translate ONLY the comments (the text after `#`). Never touch code, strings,
  variable names, plot labels, or outputs.
- Inline code `like_this`, fenced code blocks, LaTeX/math (`$...$`, `$$...$$`, including `\text{...}`
  inside math), URLs, link targets `(...)`, image paths, HTML attributes, and anchors like `(#Section-name)`.
  Translate only the **visible link text** `[this part](...)` and image alt text `![this part](...)`.
- Markdown structure: same heading levels (`#`, `##`…), same list items, same bold/italic emphasis,
  same tables (same columns and rows, header text translated), same blockquotes and HTML blocks.
- Keep in Latin script: names of software, libraries, functions, and file formats (Python, Jupyter, xarray,
  NumPy, pandas, matplotlib, conda, pip, git, GitHub, HDF5, netCDF4, GeoTIFF), dataset and mission names and
  acronyms (MERRA-2, CHIRPS, SMAP, GRACE, MODIS, Landsat, ERA5, TerraClimate, ECOSTRESS, CMIP6, SPI, SPEI, PDSI),
  people's names, and citations "(Palmer 1965)", "et al.".
- Text of software buttons/menus the learner must click (e.g. "Download All", "Customize"):
  keep the English label in quotes, and add the Amharic meaning the first time if it helps.

## 3. Technical terms

On the **first use in each notebook**, write the Amharic term followed by the English in parentheses,
e.g. "የአፈር እርጥበት (soil moisture)". After that, use only the Amharic. Use the glossary below for
consistency across all modules. If a term is missing, choose the term an Ethiopian scientist would
actually use, which is often a well-known loanword (ፋይል፣ ኮምፒውተር፣ ሞዴል). Record the choice in your notes file.

| English | Amharic |
|---|---|
| climate / weather | የአየር ንብረት / የአየር ሁኔታ |
| climate change / climate variability | የአየር ንብረት ለውጥ / የአየር ንብረት ተለዋዋጭነት |
| precipitation / rainfall | ዝናብ (precipitation) / የዝናብ መጠን |
| drought (meteorological / agricultural / hydrological / socio-economic / flash) | ድርቅ (ሚቲዎሮሎጂያዊ / የግብርና / ሃይድሮሎጂያዊ / ማኅበራዊ-ኢኮኖሚያዊ / ድንገተኛ) |
| drought index / index | የድርቅ መለኪያ / መለኪያ (index) |
| evapotranspiration (ET) | ትነትና የዕፅዋት ትንፋሽ (evapotranspiration, ET) |
| potential evapotranspiration (PET) | ሊኖር የሚችል ትነትና የዕፅዋት ትንፋሽ (PET) |
| evaporation / transpiration | ትነት / የዕፅዋት ትንፋሽ (transpiration) |
| soil moisture / humidity | የአፈር እርጥበት / የአየር እርጥበት |
| vapor pressure deficit | የእንፋሎት ግፊት ጉድለት (VPD) |
| solar radiation / air temperature | የፀሐይ ጨረር / የአየር ሙቀት |
| water budget / water balance | የውሃ ሚዛን (water budget) |
| basin, watershed / streamflow / runoff | ተፋሰስ / የወንዝ ፍሰት / የገጽ ፍሳሽ (runoff) |
| groundwater / reservoir / snowpack | የከርሰ ምድር ውሃ / የውሃ ማጠራቀሚያ / የበረዶ ክምችት |
| water cycle / carbon cycle | የውሃ ዑደት / የካርቦን ዑደት |
| dataset / data | የመረጃ ስብስብ / መረጃ |
| variable | ተለዋዋጭ |
| grid / gridded / grid cell / pixel | ፍርግርግ / ፍርግርጋዊ (gridded) / የፍርግርግ ሕዋስ / ፒክሰል |
| raster / vector | ራስተር / ቬክተር |
| spatial / temporal resolution | የቦታ ጥራት / የጊዜ ጥራት (spatial / temporal resolution) |
| time series / data cube | የጊዜ ተከታታይ መረጃ (time series) / የመረጃ ኪዩብ (data cube) |
| re-analysis | ዳግም ትንተና (re-analysis) |
| climate model / General Circulation Model / Earth System Model | የአየር ንብረት ሞዴል / አጠቃላይ የከባቢ አየር ዝውውር ሞዴል (GCM) / የምድር ሥርዓት ሞዴል (ESM) |
| remote sensing / satellite / sensor / orbit | የርቀት ዳሰሳ / ሳተላይት / ዳሳሽ (sensor) / ምህዋር |
| weather station | የአየር ሁኔታ መለኪያ ጣቢያ |
| interpolation | ኢንተርፖሌሽን (interpolation) |
| anomaly | መዛባት (anomaly) |
| mean, average / median / standard deviation | አማካይ / መካከለኛ እሴት (median) / መደበኛ ልይይት (standard deviation) |
| percentile / rolling average / seasonal | ፐርሰንታይል / ተንሸራታች አማካይ (rolling average) / ወቅታዊ |
| uncertainty / bias | የእርግጠኝነት ማነስ (uncertainty) / ወገንተኛ ስህተት (bias) |
| projection (future climate) / forecast | የወደፊት ግምት (projection) / ትንበያ (forecast) |
| land cover / land use | የመሬት ሽፋን / የመሬት አጠቃቀም |
| crop / yield / productivity | ሰብል / ምርት በሄክታር (yield) / ምርታማነት |
| photosynthesis / GPP | ፎቶሲንተሲስ / ጠቅላላ ቀዳሚ ምርታማነት (GPP) |
| soil organic carbon / soil texture / soil health | የአፈር ኦርጋኒክ ካርቦን (SOC) / የአፈር ሸካራነት (soil texture) / የአፈር ጤና |
| food security | የምግብ ዋስትና |
| open science / open source | ክፍት ሳይንስ / ክፍት ምንጭ |
| reproducible / reproducibility | ሊደገም የሚችል / ሊደገም የመቻል ባሕርይ (reproducibility) |
| workflow / pipeline | የሥራ ሂደት (workflow) |
| script / function / module / package / library | ስክሪፕት / ፋንክሽን (function) / ሞጁል / ፓኬጅ / ላይብረሪ (library) |
| software environment / dependency | የሶፍትዌር አካባቢ (environment) / ጥገኛ ሶፍትዌር (dependency) |
| install / download / upload | መጫን / ማውረድ / መስቀል (upload) |
| terminal / command line / command | ተርሚናል / የትዕዛዝ መስመር (command line) / ትዕዛዝ |
| file / folder, directory / path | ፋይል / ፎልደር / የፋይል መንገድ (path) |
| array / list / loop / index (in code) | አሬይ (array) / ሊስት (list) / ሉፕ (loop) / ኢንዴክስ |
| plot / figure / map | ግራፍ / ምስል / ካርታ |
| version control / repository / commit | የስሪት ቁጥጥር (version control) / ሪፖዚተሪ (repository) / ኮሚት (commit) |
| cloud (computing) | ክላውድ (cloud) |
| notebook / cell / kernel | ኖትቡክ / ሴል / ከርነል |
| parallel processing / algorithm | ትይዩ ማቀናበር (parallel processing) / ስልተ ቀመር (algorithm) |
| machine learning / classifier / training data | የማሽን ለርኒንግ (machine learning) / መደብ ለዪ (classifier) / የሥልጠና መረጃ |
| account / log in | መለያ (account) / መግባት |
| documentation | ሰነድ (documentation) |

### Recurring lesson phrases (use exactly)
| English | Amharic |
|---|---|
| *Part of:* | *የሞጁሉ አካል፦* |
| Previous Lesson / Next Lesson | ያለፈው ትምህርት / ቀጣዩ ትምህርት |
| Contents | ማውጫ |
| Summary / Exercise / Note / Tip | ማጠቃለያ / መልመጃ / ማሳሰቢያ / ጠቃሚ ምክር |
| Further reading / References | ተጨማሪ ንባብ / ዋቢዎች |
| Learning objectives | የትምህርቱ ዓላማዎች |
| Open Climate Data (M1) | ክፍት የአየር ንብረት መረጃ |
| Computational Climate Science (M2) | የኮምፒውተር የአየር ንብረት ሳይንስ |
| Open Science for Water Resources (M3) | ክፍት ሳይንስ ለውሃ ሀብት |
| Open Science for Soil Health (M4) | ክፍት ሳይንስ ለአፈር ጤና |
| Open Science for Crops (M5) | ክፍት ሳይንስ ለሰብሎች |

## 4. Mechanics (tool: `D:\openclimatescience_amharic\tools\nbseg.py`)

For each assigned notebook `<name>`, the English segments are already extracted to
`D:\openclimatescience_amharic\translation_work\<REPO>-AM\<name>.en.txt`.

1. Read `<name>.en.txt`. Write `<name>.am.txt` in the same folder with **exactly the same
   `<<<SEG id type>>>` header lines, in the same order**, each followed by its Amharic translation.
   - `markdown` segments: the translated cell, which may span many lines.
   - `comment` segments: ONE line that starts with `#`. If the comment is commented-out code, a URL,
     a file path or a bare identifier, copy it unchanged.
   - For a long notebook, write it in several part files (`<name>.am.part1.txt`, …) and concatenate
     them with `cat` into `<name>.am.txt`.
2. Build the notebook:
   `python D:\openclimatescience_amharic\tools\nbseg.py apply <EN_NOTEBOOK> <name>.am.txt <AM_NOTEBOOK>`
   - EN_NOTEBOOK: `D:\openclimatescience_amharic\modules_src\<REPO>\...\<name>.ipynb` (read-only, never edit)
   - AM_NOTEBOOK: `D:\openclimatescience_amharic\modules_am\<REPO>-AM\...\<name>_AM.ipynb` (same subfolder)
   It must report all segments applied, with no MISSING or UNKNOWN segments.
3. Validate: `python D:\openclimatescience_amharic\tools\nbseg.py validate <EN_NOTEBOOK> <AM_NOTEBOOK>`.
   **0 errors is required.** Fix any warnings unless they are about something that rightly stays
   English (such as a commented-out line of code).
4. **Fluency pass**: re-read your Amharic as a native reader would, without looking at the English,
   and smooth anything that sounds translated. Then rebuild and re-validate.
5. Append to `translation_work\<REPO>-AM\NOTES_FOR_REVIEWER.md` a short English section headed by the
   notebook name. List terms you chose that are not in the glossary, sentences you were unsure about
   (quote the segment id), and anything in the English source that looks wrong. Keep it brief; the
   reviewer is busy.

Use `python` from PATH. Work only inside `D:\openclimatescience_amharic\translation_work` and
`D:\openclimatescience_amharic\modules_am`. Do not use git, push, or touch any other folder.
