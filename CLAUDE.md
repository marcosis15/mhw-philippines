# Marine Heatwaves Around the Philippines — notes for Claude

## Project
Winter-break portfolio project (for NOAA Hollings, due Jan 31, 2027, and REUs).
Question: how have marine heatwaves around the Philippines changed since 1982, which coral reefs and fishing communities are most exposed, and can next-month heatwave risk be forecast?
Full step-by-step plan: `ROADMAP.md` in this folder.

## How to help me (most important)
- I write ALL the code myself. Do not write full code blocks or finished functions.
- Explain the concept and the reason for each step, give hints (function names, what to look up), and review the code I write.
- When I'm stuck, give a skeleton with comments or one worked example line, and let me fill in the rest.
- Keep explanations simple and step by step. I'm new to xarray, NetCDF, and command-line setup.
- Point out decisions (record in `DECISIONS.md`) and limitations (record in `LIMITATIONS.md`).

## Setup (done)
- Windows 11, Miniforge at `C:\Users\Quino\miniforge3`, conda env `mhw` (Python 3.12, xarray, netcdf4, dask, matplotlib, cartopy, jupyterlab, requests).
- VS Code with the `mhw` kernel; `python.condaPath` set so the env activates (without it, plotting crashed from a DLL conflict with Git's mingw64).
- Run scripts from Miniforge Prompt: `conda activate mhw`, then `cd` to this folder.
- This project lives outside OneDrive on purpose (OneDrive is nearly full).

## Decisions so far
- Focus: marine heatwaves (Hobday et al. 2016). Long-term warming and El Niño are drivers/context, not separate topics.
- Community part is a risk index (hazard × exposure × vulnerability; poverty as vulnerability), not a causal claim about income or catch.
- Data: NOAA OISST v2.1 final, from CoastWatch ERDDAP dataset `ncdcOisst21Agg`, one file per year.
- Box: lat 4–22°N, lon 112–130°E (west edge 112 to include Kalayaan/Pag-asa).
- Years: 1982–2025 (full years only for now).
- OISST stays the main dataset; 5 km Coral Reef Watch data used for reef-level validation in Phase 3.

## Where I am (as of 2026-12-17)
- Phase 1. Downloaded May 2024 by hand, opened it in xarray, made maps with cartopy coastlines.
- `src/download_oisst.py`: settings and `build_url(year)` are done and verified.
- NEXT: write `download_year(year)` (skip if exists, temp `.part` file, status check, stream in chunks, rename) and the `if __name__ == "__main__":` loop; test on 1982–1983 first, then run 1982–2025.
