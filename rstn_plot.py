# Read RSTN Data at Different Frequencies
# Simple Example Code for Plotting the Data

import pandas as pd
import numpy as np
import matplotlib.pyplot as pl
from datetime import datetime

YYYY, MM, DD = '2026', '02', '28'
df = rstn_open(YYYY, MM, DD , "san-vito")

mask_interval = (df['datetime'] >= datetime(2026,2,28,15,0,0)) & (df['datetime'] <= datetime(2026,2,28,16,0,0))
df_interval = df.loc[mask_interval]

# Frecuencias disponibles
freqs = [245, 410, 610, 1415, 2695, 4995, 8800, 15400]

# Plot todas las frecuencias
pl.figure(figsize=(12,6))
for i, f in enumerate(freqs, start=1):
    flux = df_interval.iloc[:,i]
    pl.plot(df_interval['datetime'], flux, label=f"{f} MHz")

pl.xlabel("Tiempo UT")
pl.ylabel("Flux Density [SFU]")
pl.title("Palehua - Todas las frecuencias (28 Feb 2026)")
pl.legend()
pl.grid()
pl.show()
