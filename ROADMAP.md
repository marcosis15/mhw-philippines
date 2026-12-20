# Marine Heatwaves Around the Philippines — Full Roadmap

**Research question:** How have marine heatwaves around the Philippines changed since 1982, which coral reefs and fishing communities are most exposed, and can next-month heatwave risk be forecast?

**How to use this file**
- Put it in your repo as `ROADMAP.md` and tick boxes (`- [x]`) as you go. GitHub renders them as checkboxes.
- Every step has a **Done when** line. Don't move on until it's true.
- **Hint** lines tell you what to look up. They are not code, and you write all the code.
- 🧭 marks a **decision**. Write each one in `DECISIONS.md`: what you chose, the alternatives, and why.
- ⚠️ marks a **limitation**. Write each one in `LIMITATIONS.md` as you find it, not at the end.
- 🎤 marks **questions you should be able to answer out loud** in an interview.

---

## The calendar

Your most important date: **the NOAA Hollings application closes January 31, 2027, 11:59 pm ET** (per noaa.gov). Eligibility is a bachelor's graduation date between Dec 2028 and Aug 2029, so check that this fits you. Plan to have a version you can show by about **January 20**, so you can describe it in the application.

| When | Focus | Goal you can show |
|---|---|---|
| Finals week (now – ~Dec 16) | Phase 0, plus the first map from Phase 1 | Environment works, one map of one day |
| Week 1 (~Dec 17–23) | Phase 1 | All OISST downloaded, trend map, domain time series |
| Week 2 (~Dec 24–30) | Phase 2 (holidays, so go lighter) | Heatwave detection working and validated; frequency and trend maps |
| Week 3 (~Dec 31 – Jan 6) | Phase 3A–3D | Reef heat exposure, DHW, comparison with Coral Reef Watch and bleaching years |
| Week 4 (~Jan 7–13) | Phase 3E + first version of Phase 5 | Municipality risk ranking, rough interactive map |
| Jan 14–25 | Phase 5 polish; Phase 4 only if time | Clean repo, write-up, map hosted online |
| By Jan 31 | Hollings application | Project described in your application |

Adjust the dates to your real break. **The rule: finish Phases 1–3 plus a simple map before you touch Phase 4.** An unfinished forecast is fine. An unfinished exposure analysis isn't.

---

## Phase 0 — Setup and orientation

### 0.1 Install the tools
- [ ] Download and install **Miniforge** (official conda-forge GitHub releases page, Windows x86_64 installer).
- [ ] Open "Miniforge Prompt" from the Start menu. Confirm `conda --version` works.
- [ ] Create an environment named `mhw` with Python 3.12 from the conda-forge channel, containing: `xarray netcdf4 dask matplotlib cartopy jupyterlab requests`.
  - Hint: `conda create` uses `-n` for the name and `-c` for the channel.
- [ ] Activate it, start Jupyter Lab, and in a notebook run `import xarray` with no error.
- [ ] Later (Phase 3), add: `geopandas regionmask rioxarray rasterstats scipy`. Later still (Phase 4/5): `scikit-learn folium`.
- **Done when:** `import xarray, cartopy` runs in a notebook inside the `mhw` environment.
- 🧭 Decision: conda-forge environment rather than pip on Store Python. Reason: compiled geospatial dependencies (HDF5, GDAL, PROJ).

### 0.2 Set up the repo
- [ ] Create the project folder with: `data/raw/`, `data/processed/`, `data/external/`, `notebooks/`, `src/`, `figures/`, `docs/`.
- [ ] `git init`. Create `.gitignore` with `data/`, `.ipynb_checkpoints/`, `__pycache__/`.
- [ ] Create empty `README.md`, `DECISIONS.md`, `LIMITATIONS.md`, and this `ROADMAP.md`.
- [ ] Create a GitHub repo and push. Commit early and often, with one commit per finished step.
- [ ] After the env is stable: `conda env export --from-history > environment.yml`, commit it.
- **Done when:** the repo is on GitHub with folders, docs, and `environment.yml`, and no data files.

### 0.3 Start the decisions log
Write 2–3 sentences each, in your own words:
- [ ] Main focus is marine heatwaves. Long-term warming and El Niño are explanations, not separate topics. Monsoon gets a mention only.
- [ ] Community analysis is a **risk assessment** (hazard × exposure × vulnerability), **not** a causal claim that heatwaves reduced income or catch.
- [ ] Spatial unit for communities: municipalities, through their 15 km municipal waters (fill in fully in Phase 3E).

### 0.4 Literature scan (good for a tired brain)
- [ ] Google Scholar searches: "marine heatwave Philippines", "Coral Triangle marine heatwave", "Philippines coral bleaching 2024", "degree heating weeks Philippines", "marine heatwave fisheries vulnerability".
- [ ] Make `docs/literature.md`. For each paper: citation, what they did, data, region, main finding, and **how your project differs**.
- [ ] Core papers to find and read (verify each citation yourself):
  - Hobday et al. 2016, *Progress in Oceanography*, "A hierarchical approach to defining marine heatwaves". **This is your method. Read it fully.**
  - Hobday et al. 2018, *Oceanography*, "Categorizing and naming marine heatwaves" (moderate/strong/severe/extreme categories).
  - Oliver et al. 2018, *Nature Communications*, "Longer and more frequent marine heatwaves over the past century".
  - Huang et al. 2021, *Journal of Climate*, on improvements in DOISST v2.1 (your dataset's documentation paper).
  - Skirving et al. 2020, *Remote Sensing*, on CoralTemp and the Coral Reef Watch v3.1 heat-stress products.
  - Heron et al. 2016, *Scientific Reports*, on warming trends and bleaching stress of the world's reefs.
  - The baseline debate: search "marine heatwave fixed vs shifting baseline" (e.g., Amaya et al. 2023, *Nature* comment).
- **Done when:** you have 5–10 entries and can finish this sentence: *"Previous work did ___; my project adds ___."*

🎤 Why does your project matter if global heatwave studies already exist?

---

## Phase 1 — Getting and exploring OISST

### 1.1 Understand the dataset before downloading
- [ ] Read the OISST v2.1 page on NOAA NCEI: resolution, inputs (AVHRR satellite + ships + buoys + Argo), daily, 0.25°.
- [ ] Note: the record begins **September 1981**, so the first full year is 1982.
- [ ] Note: the newest ~2 weeks are **preliminary** and replaced by final values later. ERDDAP keeps these as separate datasets (`ncdcOisst21NrtAgg` = preliminary, `ncdcOisst21Agg` = final).
- [ ] ⚠️ Limitation: v2.1 changed its input data starting in 2016 (including adding Argo floats). Part of any change around 2016 could come from the instruments rather than the ocean.
- [ ] ⚠️ Limitation: 0.25° ≈ 28 km. Coastal pixels are masked or mixed with land, and the data measures the skin/surface temperature, not the temperature at reef depth.

### 1.2 Decide your spatial box 🧭
- [ ] Your proposed box is 4–22°N, 115–130°E. **Check it against real places:**
  - Pag-asa Island (Kalayaan, Palawan) sits at about **114.3°E**, which is *outside* your box. UP scientists reported ~90–95% coral death at the nearby Sandy Cays in 2024.
  - The Kalayaan Island Group and the western edge of the Philippine EEZ extend to roughly 112°E.
- [ ] Decide: extend the west edge (e.g., to 112°E)? Your data size barely changes. Write down why.
- [ ] ⚠️ Note the West Philippine Sea is disputed territory. Say plainly which areas you include and why, without taking political positions beyond data coverage.
- **Done when:** final box coordinates are in `DECISIONS.md` with a one-line reason.

### 1.3 Estimate data size (do the arithmetic yourself)
- [ ] Number of latitudes = (north − south) / 0.25 + 1. Same for longitudes.
- [ ] Number of days from 1982-01-01 to today.
- [ ] lat × lon × days × 4 bytes. Convert to MB.
- **Done when:** you can say "my dataset is about ___ MB, so it fits in memory, but I'll still use dask because ___."

### 1.4 Manual download of one month (no code)
- [ ] Go to `coastwatch.pfeg.noaa.gov/erddap` and open `ncdcOisst21Agg`. Read the dataset page: dimension names, variables, units.
- [ ] Open the **Data Access Form**. Select one month, your box, only the `sst` variable, and file type `.nc`.
- [ ] Click "Just generate the URL" and **copy that URL into a notes file**. Then click Submit to download.
- [ ] Study the URL: how are time, depth (`zlev`), latitude and longitude written? What does each bracket `[ ]` mean?
- [ ] Save the file in `data/raw/`.
- **Done when:** you have one `.nc` file and can explain every part of its URL.

### 1.5 First look in xarray
- [ ] Open with `xr.open_dataset`. Print it. Label each part in a markdown cell: **dimensions, coordinates, data variables, attributes**.
- [ ] Drop the length-1 `zlev` dimension (look up `squeeze` or `isel`).
- [ ] Is latitude ascending or descending? (This decides how `slice()` works in `.sel`.)
- [ ] What are the units? What's the dtype? Are missing values NaN after decoding?
- [ ] Plot one day of `sst`. **The islands should appear as blank gaps.**
- [ ] Re-plot with cartopy: add coastlines and choose a projection (`PlateCarree` is fine).
- **Done when:** you have a map of one day with coastlines, saved to `figures/`.

🎤 What's the difference between a dimension and a coordinate? Between `.sel` and `.isel`?

### 1.6 Write the download script (`src/download_oisst.py`)
- [ ] Turn the URL you copied into a **template**, with the year as the part that changes.
- [ ] Loop over years 1982 → current year, requesting one year per file (`oisst_YYYY.nc`).
- [ ] **Skip** years whose file already exists, so the script is safe to rerun.
- [ ] Download to a temporary filename, then **rename** only after it finishes. (Why: a crash leaves no half-file that looks complete.)
- [ ] Check the HTTP status. If it isn't 200, stop and print the error. Don't save an error page as `.nc`.
- [ ] Hints: `requests.get(..., stream=True, timeout=...)`, `iter_content`, `pathlib.Path.exists`, `Path.rename`.
- [ ] For the current year, the final dataset ends ~2 weeks ago. 🧭 Decide: stop at the last full year, or include the partial year? (For trends, stopping at the last full year is cleaner.)
- [ ] Record the **download date** in `DECISIONS.md` (data provenance).
- [ ] Add a short header comment at the top of the script: what it does, the source, and how to run it.
- **Done when:** `data/raw/` holds one file per year with no gaps, and rerunning downloads nothing new.

### 1.7 Load everything and sanity-check
- [ ] Open all files lazily with `xr.open_mfdataset`. Look at the chunk sizes it chose.
- [ ] **Check 1, value range:** min and max of `sst`. Write your expected range first. (Tropical western Pacific: roughly mid-20s to low-30s °C.)
- [ ] **Check 2, land mask:** fraction of NaN cells. Does it look like the islands?
- [ ] **Check 3, no missing days:** compare the time coordinate to a full `pd.date_range`. Report any gaps.
- [ ] **Check 4, duplicates:** make sure no day appears twice where yearly files meet.
- [ ] **Check 5, seasonal cycle:** time series at one ocean point for 3 years. Does the warm/cool season make sense?
- [ ] Save a combined, cleaned copy to `data/processed/` (a single NetCDF or Zarr). 🧭 Note which format you chose and why.
- **Done when:** all five checks are written up in a notebook with a one-line conclusion each.

### 1.8 First science plots
- [ ] **Area-weighted domain mean** daily time series. Learn about cos(latitude) weighting and `DataArray.weighted()`. 🎤 Why weight? How much does it change things at 4–22°N?
- [ ] **Annual mean** of the domain average (`groupby("time.year")`). Plot it with a linear trend line, in °C per decade.
- [ ] **Climatology:** the average seasonal cycle, using `groupby("time.dayofyear")` or by month. Plot it.
- [ ] **Anomalies:** daily SST minus climatology. Plot the domain-mean anomaly time series and mark 1998, 2010, 2016, 2024.
- [ ] **Trend map:** per-pixel linear trend (°C/decade) of annual means. Hint: `polyfit` on a DataArray along `year`.
- [ ] **Significance** 🧭: look up Mann–Kendall test and Sen's slope. ⚠️ Autocorrelation in climate time series makes p-values look better than they are. Note this.
- [ ] **Subregions** 🧭: define 3–5 boxes (South China Sea / West Philippine Sea, Philippine Sea Pacific side, Sulu Sea, Celebes Sea, inner seas/Visayas). Plot each region's anomaly time series. Which is warming fastest?
- **Done when:** 4 clean figures in `figures/`, each with a 1–2 sentence caption in your notebook.

🎤 Why did you fit the trend on annual means (or anomalies) instead of raw daily SST?

---

## Phase 2 — Marine heatwave detection (Hobday et al. 2016)

### 2.1 Understand the definition on paper first
Before coding, write in your own words (and sketch a figure by hand):
- [ ] **Climatology:** for each calendar day, the mean SST over the baseline years, using all days within an **11-day window** centered on that date, then smoothed with a **31-day moving average**.
- [ ] **Threshold:** same approach, but the **90th percentile** instead of the mean.
- [ ] **Event:** SST above the threshold for **≥ 5 consecutive days**.
- [ ] **Merging:** two events separated by a gap of **≤ 2 days** count as one event.
- [ ] **Metrics:** duration (days), maximum intensity (peak anomaly vs. climatology), mean intensity, cumulative intensity (°C·days), onset and decline rates.
- [ ] **Categories (Hobday 2018):** moderate / strong / severe / extreme = 1–2× / 2–3× / 3–4× / >4× the (threshold − climatology) difference.
- **Done when:** you can explain all of this on a whiteboard without notes.

### 2.2 Baseline choice 🧭 (an important methods decision)
- [ ] Option A: **1982–2011**, the first 30 full years. This is common in the literature and comparable with Hobday-style studies.
- [ ] Option B: **1991–2020**, the current WMO climate normal.
- [ ] Understand the trade-off: an earlier baseline → recent years look more extreme (more heatwaves). A later baseline → fewer heatwaves counted.
- [ ] Understand **fixed vs. shifting (detrended) baselines**. A fixed baseline counts long-term warming *as* heatwaves. A shifting one counts only short-term extremes on top of warming. Both are defensible and answer different questions.
- [ ] Plan: main analysis with one choice, plus a **sensitivity analysis** with the other (Phase 2.7).

### 2.3 Build it at ONE grid point first
- [ ] Pick one ocean pixel near a well-known reef (e.g., Tubbataha in the Sulu Sea, about 8.9°N, 119.9°E). Pull out its daily time series as a pandas Series.
- [ ] Write a function for the climatology + threshold for each day of year. Hints: think about how to collect "all baseline days within ±5 days of day-of-year d", including the wrap-around between Dec 31 and Jan 1.
- [ ] 🧭 **Leap days:** Feb 29 only exists in some years. Choose a method (e.g., treat day-of-year on a 366-day calendar, or drop Feb 29) and document it.
- [ ] Apply the 31-day smoothing, including wrap-around at the year edges (hint: pad the array circularly before the rolling mean).
- [ ] Write a function that finds runs of above-threshold days (hint: a boolean array; find where runs start and stop by differencing). Keep runs ≥ 5, then merge gaps ≤ 2.
- [ ] Compute metrics per event, giving a table (pandas DataFrame) with one row per event.
- [ ] **Plot** the classic Hobday figure for 2016 or 2024: SST, climatology, threshold, and shaded heatwave periods.
- **Done when:** the plot looks right and the event table makes sense for known hot years.

### 2.4 Validate your implementation
- [ ] Install Eric Oliver's **`marineHeatWaves`** Python package (GitHub: ecjoliver/marineHeatWaves). This is the reference implementation from the Hobday group.
- [ ] Run it on the **same pixel, same baseline**. Compare event start/end dates, count, and intensities.
- [ ] Small differences are fine if you can explain them (leap-day handling, smoothing edges). Large ones mean a bug.
- [ ] Write a short "verification" section in your notebook. Reviewers love this.
- **Done when:** your detection agrees with the reference package, or every difference is explained.
- 🧭 Decision to document: "I implemented the method myself to understand it, and verified it against the reference implementation."

🎤 How do you know your heatwave detection is correct?

### 2.5 Scale to the whole grid
- [ ] Think about computation: about 5,000 ocean pixels × 16,000 days. A Python loop over pixels is fine if each pixel is fast (minutes, not hours).
- [ ] Options: loop with progress printing; `xr.apply_ufunc` with `vectorize=True`; or compute the threshold for the whole grid with xarray `groupby` and only loop for event detection. 🧭 Pick one and note why.
- [ ] Skip all-NaN (land) pixels.
- [ ] Outputs to save in `data/processed/`:
  - A daily boolean grid "in heatwave yes/no" (time × lat × lon). This is the key layer for Phase 3.
  - Per-pixel per-year summary: number of events, total heatwave days, max intensity, cumulative intensity.
  - A climatology and threshold grid (day-of-year × lat × lon). You'll reuse it in Phase 4.
- [ ] Spot-check 3 random pixels against the single-pixel version.
- **Done when:** the saved outputs open cleanly and the spot checks match.

### 2.6 Results: how have heatwaves changed?
- [ ] **Time series:** domain-average heatwave days per year, 1982–present. Mark El Niño years.
- [ ] **Maps:** mean annual heatwave days, decade by decade (1980s, 1990s, 2000s, 2010s, 2020s) as small multiples.
- [ ] **Trend maps:** change per decade in heatwave frequency, duration, and intensity.
- [ ] **Category breakdown:** how many moderate / strong / severe / extreme days per year?
- [ ] **Event maps for 1998, 2010, 2016, 2024:** total heatwave days that year, and max intensity.
- [ ] **Subregion comparison:** which seas changed most?
- [ ] Write one paragraph of findings per figure, in plain language.
- **Done when:** you can state the main finding in one sentence with numbers. For example: "Heatwave days per year rose from about __ in the 1980s to about __ in the 2020s."

### 2.7 Sensitivity analysis
- [ ] Rerun the domain summary with the other baseline (1991–2020).
- [ ] Optional: rerun with a detrended (shifting) baseline.
- [ ] One figure comparing heatwave days/year under each choice. One paragraph on how much your conclusions depend on the choice.
- **Done when:** you can say "the trend holds under both baselines" (or explain honestly where it doesn't).

### 2.8 El Niño connection
- [ ] Get the **Oceanic Niño Index (ONI)** from NOAA CPC (cpc.ncep.noaa.gov, ENSO pages / indices directory). ⚠️ CPC has updated ONI versions over time (now based on ERSSTv6), and may have moved to a "Relative ONI". **Check the CPC page for the current official index and cite the exact version you use.**
- [ ] Compare annual heatwave days with annual or peak ONI. Think about **lag**: does Philippine heat peak during El Niño or the year after? Test correlations at lags of 0, 3, 6, 9, 12 months.
- [ ] ⚠️ Correlation ≠ causation, and both series share a warming trend. 🧭 Consider detrending both before correlating.
- **Done when:** one figure plus one paragraph on ENSO timing. This also tells you which predictors to use in Phase 4.

🎤 Are Philippine marine heatwaves driven more by long-term warming or by El Niño? How did you tell them apart?

---

## Phase 3 — Reefs, heat stress, validation, and communities

### 3A. Coral reef locations
- [ ] Create an account on the **Allen Coral Atlas** (allencoralatlas.org). Registered users can download data.
- [ ] Download the Philippines: turn on the maritime boundaries layer, select the Philippines, and download the **geomorphic** layer (and benthic if you want "coral/algae" class). Check what file format the download dialog offers.
- [ ] 🧭 Version: note the Atlas version and download date. Maps change between versions.
- [ ] ⚠️ Limitations: shallow reefs only (benthic to ~10 m, geomorphic to ~15 m depth). Deeper reefs are missing.
- [ ] Load with GeoPandas. Check the CRS. Count polygons and look at total area.
- [ ] The file may be large. Simplify geometries or dissolve by class if your laptop is slow. 🧭 Document it.
- [ ] Choose which classes count as "reef" (e.g., reef flat, reef crest, slopes). 🧭 Document it.
- **Done when:** a map of Philippine reefs on top of your Phase 1 SST map.

### 3B. Linking reefs to the SST grid (the scale problem)
- [ ] Understand the mismatch: reefs are mapped at ~5 m, and OISST pixels are ~28 km. Many reefs fall in **coastal pixels OISST masks as land**.
- [ ] 🧭 Pick a method:
  - (a) Assign each OISST pixel the reef area inside it (needs the pixel grid as polygons, then an overlay). Pixels that are NaN lose their reefs.
  - (b) Assign each reef to the **nearest valid ocean pixel**. Hint: build a KDTree (`scipy.spatial.cKDTree`) of non-NaN pixel centers, then query the reef centroids.
  - (b) is usually better for coastal reefs. Use (a) to count how many reefs you would lose.
- [ ] For each reef (or reef-cell), get: heatwave days per year, max intensity, number of events, for each year 1982–present.
- [ ] Rank reefs or reef areas by (i) total heatwave days 2015–present and (ii) change between an early and a recent period (e.g., the first 20 years vs the last 20 years). 🧭 Choose and justify your comparison periods.
- [ ] **Refuges:** reefs consistently in the lowest heatwave exposure across 1998, 2010, 2016, 2024. Map them.
- **Done when:** maps of the most exposed reefs and possible refuges, plus a ranked table.

### 3C. Coral-specific heat stress: Degree Heating Weeks
**3C-1. Compute your own simplified DHW from OISST**
- [ ] Read Coral Reef Watch's methodology page: Maximum Monthly Mean (MMM), HotSpot, DHW, alert levels.
- [ ] **MMM:** for each pixel, compute monthly mean SST climatology, then take the **warmest month's** value. 🧭 Baseline years: CRW uses a specific 1985–2012-based method. Note how yours differs.
- [ ] **HotSpot** = daily SST − MMM (keep only positive values).
- [ ] **DHW** = sum of HotSpots that are **≥ 1 °C** over the previous **84 days (12 weeks)**, divided by 7. Units: °C-weeks. Hint: rolling sum over time.
- [ ] Thresholds: DHW ≥ 4 → bleaching likely. DHW ≥ 8 → severe bleaching and mortality likely. CRW has added higher alert levels in recent years, so check the current list on their site.
- [ ] Annual max DHW per pixel. Map it for 1998, 2010, 2016, 2024.

**3C-2. Compare with official Coral Reef Watch data**
- [ ] CRW daily 5 km DHW is on ERDDAP (dataset `noaacrwdhwDaily` on coastwatch.noaa.gov; DHW from 1985). Use the same skills as your OISST download: subset to your box, by year. 🧭 To save time, download only the key years plus a few normal years, or aggregate to annual maximum.
- [ ] Also look at CRW **5 km Regional Virtual Stations** for the Philippines (coralreefwatch.noaa.gov/product/vs/). These are reef-focused summaries and quick sanity checks.
- [ ] Compare: your annual max DHW vs CRW's at the same places (regrid CRW 5 km to 0.25° or sample at reef locations). Scatter plot plus correlation.
- [ ] ⚠️ They won't match exactly: different SST product (CRW uses CoralTemp), different resolution, different climatology. Explain the differences.

**3C-3. Heatwaves vs DHW (your methods angle)**
- [ ] For each reef area and year: heatwave days vs max DHW. Where do they disagree? (Expect: winter heatwaves with low DHW.)
- [ ] Which metric better separates known bleaching years (1998, 2010, 2016, 2024) from other years?
- **Done when:** one figure and one paragraph: "Heatwave counts and DHW agree on ___ but differ on ___, because ___."

🎤 Why might a marine heatwave not cause bleaching? Why use both metrics?

### 3D. Validation against real bleaching
- [ ] Known bleaching years: 1998, 2010, 2016, 2024. Did your heatwave and DHW layers spike in those years? Show it in one figure.
- [ ] Find site-level reports: 2024 reports from UP scientists in the West Philippine Sea (Escoda/Sabina Shoal ~9.7°N 116.5°E; Pag-asa ~11.0°N 114.3°E). Check whether your layers show extreme heat stress at those locations in 2024.
- [ ] Look for a **global coral bleaching observation database** (search "global coral bleaching database 1980–2020 Scientific Data"). Filter for Philippine records. Compare heat stress at sites with and without observed bleaching.
- [ ] ⚠️ Bleaching surveys are uneven: some places surveyed often, most never. Absence of a record ≠ absence of bleaching.
- **Done when:** a validation section with what matched, what didn't, and why.

### 3E. Community risk: hazard × exposure × vulnerability

**3E-1. Boundaries and municipal waters**
- [ ] Download Philippine administrative boundaries from **HDX (COD-AB Philippines)**. They include **PSGC codes**, which you need to join with PSA statistics. GADM is the fallback, but its codes don't match PSA. 🧭 Document the choice.
- [ ] Keep admin level 3 (municipalities/cities). Keep only **coastal** ones (hint: do they touch the coastline or the ocean?).
- [ ] **Municipal waters:** under the Philippine Fisheries Code (RA 8550, amended by RA 10654), municipal waters extend **15 km from the coastline** and are reserved for small-scale municipal fisherfolk. Approximate each municipality's waters as a **15 km buffer from its coastline, clipped to the ocean**.
- [ ] **Project to meters before buffering:** a 15 km buffer in degrees is wrong. Use a projected CRS (e.g., UTM zone 51N, EPSG:32651, which covers most of the country). 🎤 Why does this matter?
- [ ] ⚠️ Limitation: real municipal water boundaries are officially delineated, can overlap between neighbors, and are complicated around islands. A buffer is an approximation. Say so.
- **Done when:** a map of coastal municipalities with their 15 km municipal waters.

**3E-2. Hazard (heat on each municipality's reefs)**
- [ ] For each municipality: reefs inside its municipal waters → their heatwave days / DHW (from 3B/3C).
- [ ] Hazard metrics 🧭: mean annual heatwave days over the last 10 years; number of years with DHW ≥ 4; change since the 1980s–90s. Pick 1–2 and justify.
- [ ] Municipalities with no reefs: hazard to reefs = 0 (or exclude). Document it.

**3E-3. Exposure (how much is at stake)**
- [ ] **Reef area** within municipal waters (from 3A, in km², computed in an equal-area or projected CRS).
- [ ] **Coastal population:** WorldPop (1 km or 100 m raster, e.g., 2020) summed within X km of the coastline per municipality (hint: `rasterstats` zonal statistics). 🧭 Choose X (e.g., 2 km or 5 km) and justify.
- [ ] **Fisherfolk counts (stretch):** BFAR's FishR registry has ~2.2 million registered municipal fisherfolk nationally. Municipality-level tables don't seem to be openly posted. Check BFAR regional office sites, or file a request on foi.gov.ph (takes weeks, so start early if you want it). Use coastal population if it doesn't come through.

**3E-4. Vulnerability (ability to cope)**
- [ ] **Poverty:** PSA's **2021 City and Municipal Level Poverty Estimates** (small area estimates, psa.gov.ph/statistics/poverty-sae). Excel tables include PSGC codes **and coefficients of variation (CV)**.
- [ ] ⚠️ Use the CVs. Flag municipalities with CV > 20% as less reliable, and say so on your map. (Good, honest practice.)
- [ ] Join on PSGC codes. ⚠️ Gotcha: codes can lose leading zeros or differ in length (9 vs 10 digits) between files. Read both as **strings** and check how many rows fail to join.
- [ ] Optional: food insecurity indicators, if a municipal-level source exists (your nonprofit experience may help).
- [ ] Optional: share of employment in fishing (PSA census or Labor Force Survey, usually coarser).

**3E-5. Combine into a risk index**
- [ ] Normalize each indicator to 0–1 (min–max or percentile rank). 🧭 Choose and justify (ranks are robust to outliers).
- [ ] Combine: equal weights first (Risk = mean of hazard, exposure, vulnerability), or multiply. 🧭 Which matches "risk = hazard × exposure × vulnerability"? What changes if one part is zero?
- [ ] **Weight sensitivity:** try several weightings (e.g., hazard-heavy, vulnerability-heavy, equal). Which municipalities stay in the top 20 under **all** of them? Those are your robust findings.
- [ ] Also make a simple 2×2 map: high/low hazard × high/low vulnerability. It's easier for non-scientists to read than a single index.
- **Done when:** ranked table + choropleth map + robustness figure + one paragraph naming the most at-risk areas.

🎤 Why didn't you just correlate heatwaves with poverty or fish catch? (Answer: confounders, coarse data, and you're assessing risk, not claiming cause.)

### 3F. (Optional) Fisheries production context
- [ ] PSA OpenSTAT has municipal fisheries production by province and quarter (Quarterly Municipal Fisheries Survey, from about 2002). Treat it as **context**, e.g., "Province X produces Y tons from municipal fisheries", not as proof heatwaves reduced catch.
- [ ] If you explore correlations, label them **exploratory** and list the confounders: typhoons, fuel prices, COVID, changes in survey methods, fishing pressure.

---

## Phase 4 — Stretch: forecasting next month's heatwave risk

Only start this after Phases 1–3 and a basic map are done.

### 4.1 Define the problem precisely 🧭
- [ ] Unit: per pixel, per subregion, or per reef area? (Subregion or reef-area level is simpler and more useful.)
- [ ] Target options: (a) "Will there be ≥ 1 heatwave day next month?" (yes/no), or (b) "fraction of reef pixels in a heatwave next month" (number). Start with (a).
- [ ] Forecast time: issued at the end of month t, predicting month t+1.

### 4.2 Baselines first (the real test)
- [ ] **Climatology baseline:** the historical probability of a heatwave in that calendar month (from training years only).
- [ ] **Persistence baseline:** "if there's a heatwave this month, predict one next month."
- [ ] Your model is only interesting if it beats **both**.

### 4.3 Features (everything must be known by the end of month t)
- [ ] Current SST anomaly (this month's mean), and its change from last month.
- [ ] Heatwave days this month, and whether a heatwave is ongoing on the last day.
- [ ] ONI / ENSO state (⚠️ ONI is a 3-month centered mean, so the latest value uses future months. Use only values available at forecast time, or use monthly Niño-3.4 anomalies instead).
- [ ] Month of year (encode as sin/cos so December is next to January).
- [ ] Long-term trend term (year) 🧭, if you think it helps.

### 4.4 Avoid leakage (the most common mistake)
- [ ] **Never shuffle randomly.** Split by time: e.g., train 1982–2012, validate 2013–2018, test 2019–present. Or rolling-origin cross-validation by year.
- [ ] Compute climatology/thresholds used in features from **training years only**, or document why the Phase 2 baseline is acceptable.
- [ ] ⚠️ Neighboring pixels and consecutive months are correlated, so "many samples" overstates how much independent information you have.

### 4.5 Models and evaluation
- [ ] Logistic regression first (interpretable), then random forest (you know this from your Lake Erie project).
- [ ] Metrics: **Brier score** and **Brier skill score vs climatology**, ROC AUC, and a **reliability diagram** (are 70% forecasts right 70% of the time?).
- [ ] Look at performance in El Niño years vs others, and for 2024 specifically.
- [ ] Feature importance, plus a sentence on whether it makes physical sense.
- **Done when:** a table comparing climatology, persistence, logistic and RF on the test period, plus a reliability plot and an honest paragraph.

🎤 Did your model beat persistence? If not, what does that tell you about heatwave predictability?

---

## Phase 5 — Final product

### 5.1 Clean the repo
- [ ] `src/` holds reusable functions (download, detection, DHW, exposure). Notebooks call them and stay readable.
- [ ] Number notebooks in order: `01_explore_oisst`, `02_detect_mhw`, `03_reef_exposure`, `04_dhw_validation`, `05_community_risk`, `06_forecast`.
- [ ] Each notebook starts with a markdown cell: purpose, inputs, outputs. Restart & Run All works without errors.
- [ ] `README.md`: question, one headline figure, key findings (3 bullets), how to reproduce (env → download → run notebooks), data sources with citations and licenses, limitations link.
- [ ] Data licenses: cite OISST, CRW, Allen Coral Atlas (CC BY 4.0 per their terms, so check), HDX boundaries, PSA, WorldPop.
- [ ] Add a `LICENSE` file for your code (e.g., MIT).

### 5.2 Interactive map (Folium, the simpler choice)
- [ ] Layers: (1) municipality risk choropleth, (2) reef areas colored by heatwave exposure, (3) refuges, (4) optional heatwave-days raster as an image overlay.
- [ ] Popups: municipality name, province, risk rank, heatwave days, reef area, poverty incidence (with a "low reliability" flag if CV > 20%).
- [ ] Layer control, legend, and a short "how to read this map" box.
- [ ] 🧭 Optional: Tagalog labels or a bilingual legend.
- [ ] Simplify geometries so the HTML file loads quickly (aim for < 10–20 MB).
- [ ] Host on **GitHub Pages** (save the map as `docs/index.html`). Put the link at the top of the README.
- [ ] Alternative: Streamlit on Community Cloud if you want sliders (e.g., pick a year). It's more work, so only do it if time allows.

### 5.3 Write-up (`docs/writeup.md` or a PDF, 6–10 pages)
- [ ] **Abstract** (150 words).
- [ ] **Introduction:** why Philippine reefs and fisheries matter, what heatwaves are, the gap your project fills (from your literature notes), and your personal connection (brief).
- [ ] **Data:** each dataset, resolution, period, version, download date.
- [ ] **Methods:** heatwave detection (with your verification), baseline choice and sensitivity, DHW, reef linking, risk index, forecast setup. Copy decisions from `DECISIONS.md`.
- [ ] **Results:** trend, heatwave changes, the key bleaching years, exposed reefs and refuges, at-risk municipalities, forecast skill.
- [ ] **Validation:** CRW comparison, bleaching years, site reports.
- [ ] **Limitations:** copy from `LIMITATIONS.md` and group them (data resolution, surface vs. depth, municipal water approximation, poverty estimate reliability, bleaching record gaps, risk not causation).
- [ ] **What it means:** for reef managers, municipal governments, and fishers, carefully worded.
- [ ] **Future work.**
- [ ] Have someone outside your field read it. If they can't explain the main finding back to you, simplify.

### 5.4 Portfolio and applications
- [ ] One-paragraph project summary for applications (Hollings, REUs): question → methods → finding → why it matters.
- [ ] One headline figure that explains itself.
- [ ] Practice a 60-second spoken version and a 5-minute version.
- [ ] Mention it to a Tulane faculty member in Earth & Environmental Sciences. They may give feedback or want to see it, and that can lead to a reference.
- [ ] Hollings: check the official site for the exact essay prompts, required references and transcript deadlines, and give your references plenty of notice before Jan 31.

---

## Running lists to keep from day one

### `DECISIONS.md` (fill these in as you go)
- [ ] Environment and tools
- [ ] Data source and access method (ERDDAP final dataset), download date
- [ ] Spatial box (and whether you extended west)
- [ ] Time period (1982 → last full year?)
- [ ] Trend method (annual means vs anomalies; significance test)
- [ ] Subregion definitions
- [ ] Heatwave baseline period (and fixed vs shifting)
- [ ] Leap-day handling
- [ ] Computation approach for the full grid
- [ ] Reef classes counted as "reef"
- [ ] Reef-to-pixel method (nearest valid pixel)
- [ ] Comparison periods for "change"
- [ ] DHW climatology method vs CRW's
- [ ] Boundary source (HDX COD-AB vs GADM)
- [ ] Municipal waters approximation (15 km buffer, projection used)
- [ ] Coastal population distance
- [ ] Normalization and weighting for the risk index
- [ ] Forecast target, split, features, metrics

### `LIMITATIONS.md` (start with these)
- [ ] 0.25° resolution vs reef scale; coastal masking
- [ ] Surface temperature, not temperature at reef depth
- [ ] OISST input changes over time (e.g., 2016)
- [ ] Preliminary vs final data at the end of the record
- [ ] Baseline choice changes heatwave counts
- [ ] Allen Coral Atlas: shallow reefs only; version differences
- [ ] Simplified DHW vs official CRW product
- [ ] Sparse, uneven bleaching observations
- [ ] Municipal waters approximated by buffers; disputed areas
- [ ] Poverty estimates are model-based with uncertainty (CVs); 2021 snapshot
- [ ] Risk index reflects my weighting choices (tested via sensitivity)
- [ ] Risk ≠ observed impact; no causal claims about income or catch
- [ ] Forecast: limited independent samples; autocorrelation

---

## 🎤 Interview practice (answer these by the end)
1. What is a marine heatwave, exactly? Why 90th percentile and 5 days?
2. Why did you choose your baseline, and what happens if you change it?
3. How do you know your detection code is correct?
4. Why use both heatwaves and Degree Heating Weeks?
5. Why can't 0.25° satellite SST see individual reefs, and what did you do about it?
6. How did you validate your results against reality?
7. Why a risk index and not a correlation with poverty or catch?
8. How sensitive is your ranking to your weights?
9. Did your forecast beat simple baselines? What would improve it?
10. What's the single most important limitation of your work?
11. What would you do next with more time or data?
12. Who could use this, and how?

---

## Where to get help from me
At each **Done when**, send me: your code (or the part you're stuck on), the output or error, and what you expected. I'll review it, point out bugs or weak spots, and ask the questions a reviewer would ask. I won't write the code for you.
