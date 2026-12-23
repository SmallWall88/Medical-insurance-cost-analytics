# Medical Insurance Cost Analytics

**Bernardo Murillo · Mesa Community College · coursework recovered from Fall 2025 archives**

Descriptive analysis of historical educational insurance-charge records by smoking status and age. The original notebook includes scatterplots, boxplots and regression visualizations. Associations are not causal or individual cost predictions. Dataset origin/redistribution terms not established; individual rows excluded.

## Recomputed findings

The 1,338 rows have a median recorded charge of 9,382.03 in source units. Median charges were 7,345.41 for the 1,064 non-smoking records and 34,456.35 for the 274 smoking records. These are unadjusted descriptive comparisons, not estimates of a causal effect.

## Evidence

- [Recomputed summary](evidence/summary.json)

![Recomputed aggregate visualization](evidence/analysis.png)



The original source artifacts stay in the private semester backup. This repository contains a newly recomputed aggregate analysis of the recovered CSV. The original notebook is not shipped or claimed to have been rerun. Review dataset and course permissions before making derived results public.

## Reproduce locally

Python 3.11+; run from this directory in PowerShell:

```powershell
python -m pip install -r requirements.txt
python scripts/prepare_data.py "C:\path\to\Fall Semester 2025.zip"
python scripts/analyze.py
python scripts/verify.py
```

The preparation script extracts only named original artifacts from your private archive into ignored directories. 

## Verification and provenance

The original academic work was Bernardo Murillo's. ChatGPT prepared a new independent Python analysis, aggregate figure, documentation and reproducibility check. Original notebooks and their outputs are excluded when they contain raw records or local paths. The checks compare the rerun with captured aggregate results; they do not prove that the original visuals or measures were correct. No code license selected.

The Python analysis and aggregate comparison were rerun successfully during packaging (Python 3.11+, pandas 2.2.3, Matplotlib 3.10.8).
