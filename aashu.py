

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA_PATH = Path("1730285881-Airbnb_Open_Data.xlsx")

xls = pd.ExcelFile(DATA_PATH)
sheet = xls.sheet_names[0]
df = xls.parse(sheet)
df.columns = [str(c).strip() for c in df.columns]

# Identify likely columns
price_cols = [c for c in df.columns if 'price' in c.lower()]
price_col = price_cols[0] if price_cols else None

room_cols = [c for c in df.columns if 'room' in c.lower() and 'type' in c.lower()]
room_col = room_cols[0] if room_cols else None

nb_cols = [c for c in df.columns if 'neigh' in c.lower() or 'location' in c.lower() or 'city' in c.lower()]
nb_col = nb_cols[0] if nb_cols else None

if price_col:
    df[price_col] = df[price_col].astype(str).str.replace(r'[^0-9.\-]', '', regex=True)
    df[price_col] = pd.to_numeric(df[price_col], errors='coerce')

# Price histogram
plt.figure(figsize=(8,5))
if price_col:
    df[df[price_col].notna()][price_col].clip(upper=df[price_col].quantile(0.99)).hist(bins=40)
    plt.xlabel("Price (clipped at 99th percentile)")
    plt.ylabel("Count")
    plt.title("Distribution of Listing Prices")
else:
    plt.text(0.1, 0.5, "No price column detected in dataset", fontsize=12)
plt.tight_layout()
plt.savefig("result_price_hist.png", dpi=150)
plt.close()

# Room type counts
plt.figure(figsize=(8,5))
if room_col:
    df[room_col].value_counts().head(10).plot(kind='bar')
    plt.ylabel("Count")
    plt.title("Top Room Types")
else:
    plt.text(0.1, 0.5, "No room-type column detected", fontsize=12)
plt.tight_layout()
plt.savefig("result_roomtype_counts.png", dpi=150)
plt.close()

# Top neighbourhoods
plt.figure(figsize=(8,5))
if nb_col:
    df[nb_col].value_counts().head(10).plot(kind='bar')
    plt.ylabel("Count")
    plt.title("Top 10 Neighbourhoods / Cities by Listings")
else:
    plt.text(0.1, 0.5, "No neighbourhood/city column detected", fontsize=12)
plt.tight_layout()
plt.savefig("result_top_neighbourhoods.png", dpi=150)
plt.close()

print("Plots saved: result_price_hist.png, result_roomtype_counts.png, result_top_neighbourhoods.png")
