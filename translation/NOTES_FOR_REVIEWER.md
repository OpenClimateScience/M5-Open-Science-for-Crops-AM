# Notes for the reviewer

## Decisions already applied across all five modules
These were harmonised after translation, so every module uses the same wording. Please change them everywhere if you prefer another term.
- "Best Practice" → **ምርጥ ተሞክሮ**; "Pay Attention" → **ልብ ይበሉ**; "Challenge" (exercise heading) → **ተግዳሮት**
- argument → **አርጉመንት**; bounding box → **የወሰን ሳጥን**; global variable → **ግሎባል ተለዋዋጭ**
- Gregorian months are transliterated (ጃንዋሪ, ኦገስት, …), not Ethiopian months, so dates are not shifted.
- Seasons: ክረምት/በጋ are avoided for northern-hemisphere summer/winter (they mean the Ethiopian rainy/dry seasons); the English is given in brackets instead, e.g. ዊንተር (winter), የበጋ (spring/summer).
- Plot labels, variable names and outputs inside code stay in English, so code runs unchanged and figures render without Ethiopic fonts.
- Problems found in the English source are listed below; they were translated as written, not silently fixed.

## Translator notes, per notebook


## 03_Setting_Up_Data_Processing_Workflows

Terms not in the glossary (please harmonise with 01–02 if they differ):
- Module title link: «ክፍት የአየር ንብረት ሳይንስ ለሰብሎችና ለሰብል ሁኔታዎች» (full English title "Open Climate Science for Crops & Crop Conditions"; the glossary's short M5 name is ክፍት ሳይንስ ለሰብሎች).
- water requirement satisfaction index (WRSI) = የውሃ ፍላጎት እርካታ መለኪያ; Overview = አጠቃላይ እይታ
- Snakemake rule = ደንብ (rule); task = ተግባር; keyword = ቁልፍ ቃል; configuration file = የውቅር ፋይል; key-value pair = የቁልፍ-እሴት ጥንድ; input/output file = የግብዓት / የውጤት ፋይል; target = ዒላማ
- resample = ዳግም ናሙና መውሰድ; project / projection = ፕሮጀክሽን መቀየር / ፕሮጀክሽን; majority resampling = በብዙኃኑ እሴት ላይ የተመሠረተ ዳግም ናሙና
- bounding box = የወሰን ሳጥን; coordinate reference system = የመጋጠሚያ ማጣቀሻ ሥርዓት (CRS); tile = ታይል; granule = ግራኑል; 8-day composite = የ8 ቀን ጥምር; easting/northing = በሜትር ወደ ምሥራቅ / ወደ ሰሜን
- method = ሜተድ; attribute = አትሪቢዩት; argument = አርጉመንት; tuple = ቱፕል; wildcard = ዋይልድካርድ; metadata = ሜታዳታ; memory = ማኅደረ ትውስታ; progress bar = የሂደቱን ደረጃ የሚያሳይ አሞሌ
- Callout headings: Challenge = ተግዳሮት; Best Practice = ምርጥ ተሞክሮ; Pay Attention = ልብ ይበሉ; All Operating Systems = ለሁሉም ኦፐሬቲንግ ሲስተሞች
- Croplands = የእርሻ መሬት; derived data products = የተዘጋጁ (derived) የመረጃ ምርቶች

Unsure: c25 "high-level description" → «አጠቃላይ (ከፍተኛ ደረጃ) መግለጫ»; c28 rule "cannot be executed / won't be executed" → «ሊፈጸም አይችልም / አይፈጸምም».

Possible problems in the English source (translated as written unless noted):
- c2: the GPM mission is "Global Precipitation *Measurement*", not "Monitoring" (kept as written). The list after "Specifically, we want to:" has only one item.
- c19: "There are a few of things", "The datatype… we use in `np.uint8`", "we gave if the `.tiff`"; also the rasterio function is `reproject()`, not `project()` (inline code kept).
- c26, c28, c68: the HTML `<span style="color:red">Pay Attention</red>` has a mismatched closing tag (kept unchanged).
- c28: "read out input file", "re-run one more or rules"; c47 "formatter"; c64 "another things"; c68 "in out `process_et.py`".
- c29: "Hargreave's equation". I wrote the correct name, Hargreaves.
- c40: "the comma is necessary if we have multiple rules" probably means multiple *params*. I translated it literally.

## 04_Writing_a_Transparent_Algorithm

Terms not in the glossary:
- transparent algorithm = ግልጽ ስልተ ቀመር; implement / implementation = መተግበር / አተገባበር; correct vs accurate = ትክክለኛ vs ለእውነታው ቅርብ (accurate) / ቅርበት (accuracy)
- authoritative description = ዋና ማጣቀሻ መግለጫ; natural language = የሰው ቋንቋ; peer review = አቻ ግምገማ; white paper = ነጭ ወረቀት
- field capacity (FC) = የአፈር ውሃ የመያዝ አቅም; rooting depth = የሥር ጥልቀት; root fraction = የሥር ክፍልፋይ; crop coefficient = የሰብል ኮፊሸንት; critical soil water level = ወሳኙ የአፈር ውሃ መጠን; soil water content = የአፈር ውሃ መጠን; plant available water = ለዕፅዋት የሚገኝ ውሃ
- sandy loam = አሸዋማ ሎም; Spring Wheat = የፀደይ ስንዴ (I avoided በልግ, which in Ethiopia is a specific rainy season); sowing / maturity / harvest = ዘር መዝራት / ብስለት / ምርት መሰብሰብ
- interface = በይነገጽ; function signature = የፋንክሽን ፊርማ; unit test = የዩኒት ሙከራ; numeric data type = የቁጥር የመረጃ ዓይነት; precision = ትክክለኝነት; gradient = ቅልመት; leap year = የሊፕ ዓመት
- Gregorian months transliterated (ኦክቶበር, ኖቬምበር, ፌብሩዋሪ, ኤፕሪል, ጁን) rather than Ethiopian month names, which would shift the dates.
- Place names in Ethiopic with Latin on first use: ቱኒስ (Tunis), ቲያሬት (Tiaret).

Unsure: c26 sentence on the crop coefficient and root fraction («…ከሥሩ ጥልቀት ምን ያህሉን መቶኛ እንደደረሰበት…»); c39 "But wait---" → «ነገር ግን ቆም ብለን እናስብ---».

Possible problems in the English source:
- c51: "the Tunis region of northern Algeria". Tunis is in Tunisia. Translated as written; the author should check.
- c18: SWC is used for both "initial soil water content" (c7) and "critical soil water level". The FC formula divides 0.23 m³/m³ by 1.5 m and gets 0.153 m; a depth of water should come from multiplying (0.23 × 1.5 m = 0.345 m), so the units look inconsistent. Math kept unchanged.
- Typos: c2 "you are try to figure", c24 "lienarly", c27 "Desiging", c30 "thoughout", c32 "funciton", c51 "that those"; c18 "occured".
- c57 References: the citations are kept in English as the brief requires, which is why the validator warns "markdown looks untranslated". Only the heading is translated.

## 01_Creating_a_Project_Plan

Terms not in the glossary:
- environment manager = የአካባቢ አስተዳዳሪ; package manager = የፓኬጅ አስተዳዳሪ; workflow management = የሥራ ሂደት አስተዳደር; virtual environment = ምናባዊ አካባቢ; executable = ተፈጻሚ ፋይል
- abstraction = ረቂቅነት; decomposition = ክፍፍል; computational thinking = ኮምፒውቴሽናል አስተሳሰብ
- volumetric water content = መጠነ-ይዘታዊ የውሃ ይዘት (VWC); rooting depth = የሥር ጥልቀት; critical soil water level = ወሳኝ የአፈር ውሃ መጠን; plant available water = ለተክሉ የሚገኝ ውሃ (PAW); water-holding capacity = ውሃ የመያዝ አቅም; actual ET = ትክክለኛው ትነትና የዕፅዋት ትንፋሽ (AET); water stress = የውሃ እጥረት ጫና; time step = የጊዜ ደረጃ; coefficients = ኮፊሸንቶች
- FAO = ምግብና እርሻ ድርጅት (FAO)

Source issues: typos "knoweldge", "developent", "introduce to" (c1, c2). The translation is not affected.

## 02_Creating_a_Reproducible_Research_Environment

Terms not in the glossary (argument/attribute/"All Operating Systems" harmonised with 03–04):
- argument = አርጉመንት; attribute = አትሪቢዩት; interpreter = ኢንተርፕሪተር; shell = ሼል; snapshot = ቅጽበታዊ ቅጂ; text editor = የጽሑፍ አርታኢ; file extension = ቅጥያ; syntax = አገባብ; core = ኮር; task = ሥራ; progress bars = የሂደት አመልካቾች (03 uses «የሂደቱን ደረጃ የሚያሳይ አሞሌ», so harmonise if you prefer)
- Callouts: Pay Attention = ልብ ይበሉ; Windows / Mac OS/X / GNU/Linux kept in Latin

Source issues (left as is):
- c4 runs `cd demo-M3-project`, but the pixi.toml shown is named "demo-M5-project". This is inside a code block, so it is unchanged.
- c10 has the HTML `<span style="color:red">Pay Attention</red>` (wrong closing tag). It is kept unchanged.
- c5 says pyproject.toml was "seen in Module 4". M4 (soil health) does not use it; this may mean M2/M3.
- Comments inside fenced shell blocks stay in English (the validator requires code blocks to be unchanged).

README (M5): the 03/04 link titles follow the other translator's headings. The README still lists `pip install xarray netcdf4 dask`, even though the module uses Pixi (source as is).
