# Decisions

Each entry: what I chose, the alternatives, and why.

## Scope

### Main focus: marine heatwaves
- **Chose:** marine heatwaves, defined following Hobday et al. (2016), as the main topic.
- **Alternatives:** separate studies of long-term SST warming, El Niño impacts, or monsoon variability.
- **Why:** heatwaves are what directly stress reefs and fisheries. Long-term warming and El Niño are treated as *drivers* that help explain the heatwaves, not as separate topics. The monsoon only gets a mention.

### Community analysis is a risk assessment, not a causal claim
- **Chose:** a risk index, risk = hazard × exposure × vulnerability (with poverty as vulnerability).
- **Alternatives:** correlating heatwaves directly with income or fish catch.
- **Why:** income and catch depend on many confounders (typhoons, fuel prices, COVID, fishing pressure, survey changes), and the available data is coarse. A risk index shows *where* people are most exposed without claiming that heatwaves *caused* a specific loss.

### Spatial unit for communities: municipalities
- **Chose:** coastal municipalities, linked to reefs through their 15 km municipal waters (details in Phase 3E).
- **Why:** municipalities manage municipal waters under the Fisheries Code, and poverty statistics are published at this level.

## Tools

### Environment: conda-forge (Miniforge)
- **Chose:** a conda environment (`mhw`, Python 3.12) from conda-forge.
- **Alternatives:** pip on the Microsoft Store Python.
- **Why:** geospatial packages depend on compiled libraries (HDF5, GDAL, PROJ) that conda installs reliably on Windows, and pip often doesn't.

## Data

### SST dataset: NOAA OISST v2.1, final version
- **Chose:** daily 0.25° OISST v2.1 from the CoastWatch ERDDAP dataset `ncdcOisst21Agg` (final values).
- **Alternatives:** `ncdcOisst21NrtAgg` (preliminary, near-real-time); higher-resolution products like CoralTemp.
- **Why:** OISST is the standard dataset for marine heatwave studies and goes back to 1981. The final version doesn't change later, unlike the preliminary one, so results are reproducible. The 5 km Coral Reef Watch data is used only for reef-level validation in Phase 3.

### Download method
- **Chose:** a Python script (`src/download_oisst.py`) that requests one NetCDF file per year from ERDDAP, skips years that already exist, and saves to a temporary `.part` file that is renamed only after the download finishes.
- **Why:** yearly files are small (~8 MB) and easy to rerun individually. Skipping makes the script safe to rerun. The `.part` file means a crashed download can't be mistaken for a complete one.
- **Download date:** 1982 on 2026-12-18; 1983–2025 on 2026-12-19.

### Spatial box: 4–22°N, 112–130°E
- **Chose:** lat 4–22°N, lon 112–130°E.
- **Alternatives:** the original plan of 115–130°E.
- **Why:** 115°E would leave out Pag-asa Island (~114.3°E) and the Kalayaan Island Group, where severe coral death was reported in 2024. Extending to 112°E covers the western Philippine EEZ, and the data size barely changes.

### Time period: 1982–2025
- **Chose:** full years 1982–2025.
- **Alternatives:** starting in September 1981 (start of the record), or including the partial current year.
- **Why:** 1982 is the first full year. Stopping at the last full year keeps annual statistics and trends clean, since a partial year would be compared unfairly with full years.
