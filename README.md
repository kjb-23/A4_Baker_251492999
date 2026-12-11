# CEE 9535 Assignment 4: Hamilton RBG CS vs. Daymet V4 R1 Daily Precipitation

Reproducible hydroclimate comparison of single-pixel Daymet V4 R1 daily precipitation (`43.283° N, -79.883° W`) against observed daily precipitation at Environment and Climate Change Canada (ECCC) station **Hamilton RBG CS (`6153301`)** over 1999–2023 (21 eligible common years with ≥ 90% daily completeness).

## 1. Install (once)

    python -m venv .venv
    source .venv/bin/activate      # Windows PowerShell: .venv\Scripts\Activate.ps1
    pip install -r requirements.txt

## 2. Run

    bash run.sh          # Windows: .\run.bat, or: python src/analysis.py
This reads only `data/raw/` and needs no network or account. Retrieval is separate: `python src/fetch_data.py`

## 3. What comes out, and how long it takes

- `figures/compare.png`: the two annual-maximum daily precipitation series (Hamilton RBG CS `6153301` and Daymet V4 R1 1 km cell, 1999–2023) and their 1:1 scatter
- `results/compare_table.csv`: common years, means, bias with its 95 % bootstrap interval, ratio, Pearson, RMSE, Gumbel 10-year values, Sen's slopes and Mann-Kendall p-values
About five seconds on a laptop. No download: the two input files (`daymet_43.283_-79.883_1999_2023.csv` and `eccc_daily_6153301_1999_2023.csv`) are in `data/raw/` (see `DATA_CARD.md` for where they came from).

## 4. Code licence

MIT License (see `LICENSE`).

## 5. Data and citations

`data/raw/daymet_43.283_-79.883_1999_2023.csv`: Daymet V4 R1 (Thornton et al. 2022, https://doi.org/10.3334/ORNLDAAC/2129), single 1 km grid cell at `43.283° N, -79.883° W`, 1999 to 2023; CC0 1.0 Universal Public Domain Dedication. `data/raw/eccc_daily_6153301_1999_2023.csv`: ECCC Historical Climate Data (`CLIMATE_IDENTIFIER=6153301`, Hamilton RBG CS), retrieved via the MSC GeoMet OGC API, 1999 to 2023; Open Government Licence – Canada. Repository citation: see `CITATION.cff`.