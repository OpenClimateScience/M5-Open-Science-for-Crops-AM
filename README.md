> **ይህ የ[«Open Science for Crops»](https://github.com/OpenClimateScience/M5-Open-Science-for-Crops) ሞጁል የአማርኛ ትርጉም ነው።** *This is the Amharic translation of the [Open Science for Crops](https://github.com/OpenClimateScience/M5-Open-Science-for-Crops) module.*

[![DOI](https://zenodo.org/badge/967615825.svg)](https://doi.org/10.5281/zenodo.18393840)

M5: ክፍት ሳይንስ ለሰብል ሁኔታዎች
====================================

> የNASA የመረጃ ስብስቦችን የሰብል ሁኔታዎችን በካርታ ለማሳየት እንዴት መጠቀም እንችላለን?

የ[ክፍት የአየር ንብረት ሳይንስ ሥርዓተ ትምህርታችን](https://openclimatescience.github.io/am/curriculum) አምስተኛው ሞጁል፣ የሰብል ሁኔታዎችን እንደ ጭብጥ ምሳሌ በመጠቀም ሊደገም የሚችል (reproducible) የኮምፒውቴሽናል ሳይንስ ፕሮጀክት እንዴት እንደሚጀመር ያተኩራል። **ይህንን ሞጁል ሲያጠናቅቁ የሚከተሉትን ማድረግ ይችላሉ፦**

- ስለ ዕፅዋት ምርታማነት፣ ሁኔታ እና ትነትና የዕፅዋት ትንፋሽ (evapotranspiration) የሚገልጹ በሳተላይት ላይ የተመሠረቱ የመረጃ ስብስቦችን ማግኘትና መጠቀም።
- የግብርና ሰብሎችን የውሃ ፍላጎት የሚያሳይ መለኪያ (index) ማስላት


ማውጫ
---------------

1. [የፕሮጀክት ዕቅድ ማዘጋጀት](https://github.com/OpenClimateScience/M5-Open-Science-for-Crops-AM/blob/main/notebooks/01_Creating_a_Project_Plan_AM.ipynb)
2. [ሊደገም የሚችል የምርምር አካባቢ መፍጠር](https://github.com/OpenClimateScience/M5-Open-Science-for-Crops-AM/blob/main/notebooks/02_Creating_a_Reproducible_Research_Environment_AM.ipynb)
3. [የመረጃ ማቀናበሪያ የሥራ ሂደቶችን ማዘጋጀት](https://github.com/OpenClimateScience/M5-Open-Science-for-Crops-AM/blob/main/notebooks/03_Setting_Up_Data_Processing_Workflows_AM.ipynb)
4. [ግልጽ ስልተ ቀመር መጻፍ](https://github.com/OpenClimateScience/M5-Open-Science-for-Crops-AM/blob/main/notebooks/04_Writing_a_Transparent_Algorithm_AM.ipynb)


መጀመሪያ ደረጃዎች
---------------

[የመጫኛ መመሪያችንን እዚህ ይመልከቱ።](https://github.com/OpenClimateScience/M1-Open-Climate-Data-AM/blob/main/HOW_TO_INSTALL.md)

በዚህ ሪፖዚተሪ (repository) ውስጥ ያሉትን ኖትቡኮች [Github Codespaces](https://docs.github.com/en/codespaces/overview)ን በመጠቀም ወይም እንደ [VSCode Dev Container](https://code.visualstudio.com/docs/devcontainers/containers) ማስኬድ ይችላሉ። ኮንቴይነርዎ መሥራት ከጀመረ በኋላ Jupyter Notebookን እንደሚከተለው ያስጀምሩ፦

```sh
# Create your own password when prompted
jupyter server password

# Then, launch Jupyter Notebook; enter your password when prompted
jupyter notebook
```

**ለመልመጃዎቹ የሚያስፈልጉትን የPython ላይብረሪዎች በ`pip` የፓኬጅ አስተዳዳሪ መጫን ይቻላል፦**

```sh
pip install xarray netcdf4 dask
```


የትምህርቱ ውጤቶች
-----------------

ይህ ኮርስ የሚከተሉትን [በኮምፒውቴሽናል የመረጃ ሳይንስ ዋና ዋና ብቃቶች (Core Competencies in Computational Data Science)](https://github.com/OpenClimateScience/Core-Competencies/blob/main/ScienceCore-Competencies.md) ይሸፍናል፦

- በኮድ፣ በውጤቶችና በሜታዳታ (metadata) መካከል ያሉትን ግንኙነቶች ይመዘግባል (CC1.5)
- የሶፍትዌር ጥገኛዎችን (dependencies) ለመጫንና ለማስተዳደር የፓኬጅ አስተዳዳሪ ይጠቀማል (CC1.10)
- የኮምፒውቴሽን የሥራ ሂደትን (workflow) ማስፋት ይችላል (CC2.6)
- የሶፍትዌር ልቀቶችንና የስሪት አሰጣጥን (versioning) ይረዳል (CC4.4)

**በተጨማሪም ተማሪዎች የሚከተሉትን እንዴት ማድረግ እንደሚችሉ ያያሉ፦**

- የሶፍትዌር አካባቢን (software environment) እና ጥገኛዎችን ለማስተዳደር [Pixi](https://pixi.sh/latest/)ን መጠቀም
- ሊደገሙ የሚችሉ ሥራዎችን በራስ-ሰር ለማከናወን [Snakemake](https://snakemake.github.io/)ን መጠቀም
- የውሃ ፍላጎት እርካታ መለኪያን (Water Requirements Satisfaction Index) ማስላት


ምስጋና
----------------

ይህ ሥርዓተ ትምህርት ሊዘጋጅ የቻለው የ[NASA TOPS ፕሮግራም](https://nasa.github.io/Transform-to-Open-Science/) አካል ከሆነው የNASA Transition to Open Science (TOPS) Training ፕሮግራም በተገኘ ድጋፍ (80NSSC23K0864) ነው።
