# Data card: gridded product

| Field | Entry |
|---|---|
| Dataset name and version | Daymet Daily Surface Weather Data on a 1-km Grid for North America, Version 4 R1 |
| Provider and citation (with DOI) | ORNL DAAC; Thornton, M. M., Shrestha, R., Wei, Y., Thornton, P. E., Kao, S.-C., & Wilson, B. E. (2022). *Daymet: Daily Surface Weather Data on a 1-km Grid for North America, Version 4 R1*. ORNL DAAC, Oak Ridge, Tennessee, USA. https://doi.org/10.3334/ORNLDAAC/2129 |
| Variables, units as stated in the metadata | `prcp` (`mm/day`), `tmax` (`degrees C`), `tmin` (`degrees C`) |
| Spatial coverage and resolution; the point or box retrieved | North America, 1 km × 1 km grid; single grid cell extracted at `43.283° N, -79.883° W` (colocated with Hamilton RBG CS) |
| Temporal coverage and step; the period retrieved | 1980 to present, daily (365-day calendar); `1999-01-01` to `2023-12-31` (25 years) retrieved |
| Access route (API, client and client version) | Daymet Single Pixel Extraction API (`https://daymet.ornl.gov/single-pixel/api/data`), retrieved via Python (`urllib.request` / `pandas`) in `src/fetch_data.py` (no account required) |
| Exact query | `https://daymet.ornl.gov/single-pixel/api/data?lat=43.283&lon=-79.883&vars=prcp%2Ctmax%2Ctmin&start=1999-01-01&end=2023-12-31` (saved as `data/raw/daymet_43.283_-79.883_1999_2023.csv`) |
| Date and time of the request (UTC) and checksum | `2026-12-11T03:31:35` UTC; SHA-256: `fd4bec3fda7ac7bc9f55c266b013dd7a25307a70a400c414970b6603a54cea13` |
| Licence, linked, with attribution and redistribution conditions | [CC0 1.0 Universal Public Domain Dedication](https://creativecommons.org/publicdomain/zero/1.0/) (ORNL DAAC Open Data Policy). No legal restriction on redistribution in a public repository; academic citation to Thornton et al. (2022) and DOI `10.3334/ORNLDAAC/2129` is requested. |
| Known limitations the provider states | Interpolated from surface station observations (subject to gauge undercatch and spatial smoothing); follows a strict 365-day calendar where 31 December is omitted in leap years (`2000, 2004, 2008, 2012, 2016, 2020`). |
| Conversions applied after retrieval | None (`mm/day` retained as delivered); API metadata header lines skipped and column header `prcp (mm/day)` stripped to `prcp` in `src/fetch_data.py`. |
| Retrieval checks performed | 9,125 daily rows returned for 25 years × 365 days (expected 9,125); units verified as `mm/day` from raw API header lines; daily values spot-checked against the Daymet single-pixel web viewer and ECCC station records. |

## Observed series used for the comparison

| Field | Entry |
|---|---|
| Station or gauge identifier and name | `6153301` — Hamilton RBG CS (Royal Botanical Gardens, Hamilton, Ontario; `43.283° N, -79.883° W`) |
| Provider, access route, exact query, and licence | Environment and Climate Change Canada (ECCC) Historical Climate Data via MSC GeoMet OGC API (`https://api.weather.gc.ca/collections/climate-daily/items?f=json&CLIMATE_IDENTIFIER=6153301&datetime=1999-01-01/2023-12-31&sortby=LOCAL_DATE&limit=10000&properties=LOCAL_DATE,TOTAL_PRECIPITATION,TOTAL_PRECIPITATION_FLAG,MEAN_TEMPERATURE,MAX_TEMPERATURE,MIN_TEMPERATURE`), retrieved via Python (`urllib.request` / `pandas`) in `src/fetch_data.py` (saved as `data/raw/eccc_daily_6153301_1999_2023.csv`). Licensed under the [Open Government Licence – Canada](https://open.canada.ca/en/open-government-licence-canada), which permits copying, modifying, and redistributing in a public repository provided ECCC is attributed and the licence is linked. |
| Date and time of the request (UTC) and checksum | `2026-12-11T03:31:37` UTC; SHA-256: `0c780a4f95480f84bac2367ba8c0a5a65e3c48ad556e16d6005e31a2509fc74a` |
| Variables, units, and conversions | `TOTAL_PRECIPITATION` (`mm`), `TOTAL_PRECIPITATION_FLAG`, `MEAN_TEMPERATURE`, `MAX_TEMPERATURE`, `MIN_TEMPERATURE` (`degrees C`). Converted to numeric with missing/flagged entries coerced to `NaN` (`mm` retained); aggregated to calendar-year annual maxima (`annual_max`) for years with ≥ 90% valid days (`≥ 328.5` days). |
| Period, completeness, and retrieval checks | `1999-01-01` to `2023-12-31` (25 years); years with < 90% valid daily observations excluded (`2000`, `2017`, `2019`, `2020` excluded, leaving 21 common eligible years); units verified from MSC GeoMet collection schema (`mm`); spot-checked against ECCC Historical Climate Data web portal. |
| Distance and elevation difference from the gridded point | 0 km offset (`43.283° N, -79.883° W` falls directly inside the retrieved 1 km × 1 km Daymet grid cell); station elevation ~102 m a.s.l. (lake-effect / Niagara Escarpment microclimate near Cootes Paradise).