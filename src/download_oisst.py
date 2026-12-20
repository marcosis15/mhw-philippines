"""This script grabs ERDDAP year sea surface temperature files for the Philippines.
The data is OISST v2.1, for 4–22°N, 112–130°E, years 1982–2025.
Then it grabs the missing dates from the year files and pulls the NCEI daily files.
The year data is put into data/raw/ and the day data is in data/raw/ncei/.
To run, select the mhw interpreter and click ▶. 
Safe to rerun: files that already exist are skipped." That says why it's safe to rerun."""
from pathlib import Path
import requests
import time
import xarray as xr
import pandas as pd
BASE_URL = "https://coastwatch.pfeg.noaa.gov/erddap/griddap/"
DATASET_ID = "ncdcOisst21Agg"
LAT_MIN, LAT_MAX = 4, 22
LON_MIN, LON_MAX = 112, 130
FIRST_YEAR, LAST_YEAR = 1982, 2025
OUT_DIR = Path(__file__).resolve().parent.parent/ "data" / "raw"
NCEI_DIR = OUT_DIR / "ncei"
def build_url(year):
    url = (
        f"{BASE_URL}{DATASET_ID}.nc?sst"
        f"%5B({year}-01-01T12:00:00Z):1:({year}-12-31T12:00:00Z)%5D"
        f"%5B(0.0):1:(0.0)%5D"
        f"%5B({LAT_MIN}):1:({LAT_MAX})%5D"
        f"%5B({LON_MIN}):1:({LON_MAX})%5D"
    )
    return url
def download_year(year):
    final_path = OUT_DIR / f"oisst_{year}.nc"
    part_path = OUT_DIR / f"oisst_{year}.nc.part"
    if final_path.exists():
        print(f"{final_path} already exists, skipping")
        return
    url = build_url(year)
    with requests.get(url, stream=True, timeout=(30, 300)) as r:
        if r.status_code != 200:
            print(year, r.status_code)
            print(r.text[0:500])
            raise RuntimeError("Download Failed")
        with open(part_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=1024 * 1024):
                f.write(chunk)
    part_path.rename(final_path)
    print(year,f"{final_path.stat().st_size/1e6:.1f} MB")
    time.sleep(1)
def missing_days(year):
    final_path = OUT_DIR / f"oisst_{year}.nc"
    with xr.open_dataset(final_path) as ds:
        have = pd.DatetimeIndex(ds.time.values).normalize()
        full = pd.date_range(f"{year}-01-01",f"{year}-12-31")
        return full.difference(have)
def build_ncei_url(date):
    url = (
        "https://www.ncei.noaa.gov/data/sea-surface-temperature-optimum-interpolation/v2.1/access/avhrr/"
        f"{date.strftime("%Y%m")}/oisst-avhrr-v02r01.{date.strftime("%Y%m%d")}.nc"
    )
    return url
def download_day(date):
    final_path = NCEI_DIR / f"oisst_{date.strftime("%Y%m%d")}.nc"
    part_path = NCEI_DIR / f"global_{date.strftime("%Y%m%d")}.nc.part"
    if final_path.exists():
        print(f"{final_path} already exists, skipping")
        return
    url = build_ncei_url(date)
    with requests.get(url, stream=True, timeout=(30, 300)) as r:
        if r.status_code != 200:
            print(date, r.status_code)
            print(r.text[0:500])
            raise RuntimeError("Download Failed")
        with open(part_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=1024 * 1024):
                f.write(chunk)
    with xr.open_dataset(part_path) as ds:
        box = ds["sst"].sel(lat=slice(4, 22.125), lon=slice(112, 130.125)).rename({"lat":"latitude", "lon":"longitude"})
        box.to_netcdf(final_path)
    part_path.unlink()
    print(f"{date} saved")
    time.sleep(1)
if __name__ == "__main__":
    print(OUT_DIR)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    NCEI_DIR.mkdir(parents=True, exist_ok=True)
    for year in range(FIRST_YEAR, LAST_YEAR + 1):
        download_year(year)
        for date in missing_days(year):
            download_day(date)
    

