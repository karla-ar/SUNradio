## Create by KFLA - PE
## This function download the RSTN data from "https://www.ngdc.noaa.gov/stp/space-weather/solar-data/solar-features/solar-radio/rstn-1-second/"

import requests
import gzip
import shutil
import os

def rstn_open(year: str, month: str, day: str, station: str, output_dir: str = "RSTN_data"):
    """
    Download and decompress RSTN data for a specific station and date.
    Files are saved inside the 'RSTN_data' folder.
    """
    # Create 'RSTN_data' folder if it does not exist
    os.makedirs(output_dir, exist_ok=True)

    month_map = {
        "01": "jan", "02": "feb", "03": "mar", "04": "apr",
        "05": "may", "06": "jun", "07": "jul", "08": "aug",
        "09": "sep", "10": "oct", "11": "nov", "12": "dec"
    }
    
    station_suffix = {
        "san-vito": "lis",
        "sagamore-hill": "k7o",
        "palehua": "phf",
        "learmonth": "apl"
    }
    
    if station not in station_suffix:
        raise ValueError(f"Station '{station}' not recognized. Use one of: {list(station_suffix.keys())}")
    
    month_abbr = month_map[month]
    suffix = station_suffix[station]
    filename_gz = f"{day}{month_abbr}{year[-2:]}.{suffix}.gz"
    filename_out = filename_gz.replace(".gz", "")
    
    url = f"https://www.ngdc.noaa.gov/stp/space-weather/solar-data/solar-features/solar-radio/rstn-1-second/{station}/{year}/{month}/{filename_gz}"
    
    print(f"Downloading from: {url}")
    
    # Download file
    response = requests.get(url)
    if response.status_code != 200:
        raise Exception(f"Could not download the file from {url}")
    
    gz_path = os.path.join(output_dir, filename_gz)
    out_path = os.path.join(output_dir, filename_out)
    
    with open(gz_path, "wb") as f:
        f.write(response.content)
    
    # Decompress file
    with gzip.open(gz_path, "rb") as f_in:
        with open(out_path, "wb") as f_out:
            shutil.copyfileobj(f_in, f_out)
    
    print(f"File decompressed at: {out_path}")
    return out_path
