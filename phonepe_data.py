"""Load and clean the PhonePe Pulse CSVs. Shared by the notebook and the Streamlit app."""
import json
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent / "data"
KEYS = ["state", "year", "quarter"]
LAKH_CRORE = 1e12  # 1 lakh crore = 10^12 rupees

# Slugs whose title-cased form differs from the name in india_states.geojson (ST_NM)
GEO_NAMES = {
    "andaman-&-nicobar-islands": "Andaman & Nicobar",
    "dadra-&-nagar-haveli-&-daman-&-diu": "Dadra and Nagar Haveli and Daman and Diu",
}


def state_name(slug):
    return GEO_NAMES.get(slug, slug.replace("-", " ").title())


def load(name):
    """Read one CSV, tidy state/district names and add a quarterly period."""
    df = pd.read_csv(DATA / f"{name}.csv")
    df["state"] = df["state"].map(state_name)
    if "district" in df:
        df["district"] = df["district"].str.replace(r" district$", "", regex=True).str.title()
    df["period"] = pd.PeriodIndex.from_fields(year=df["year"], quarter=df["quarter"], freq="Q")
    return df


def load_geojson():
    with open(DATA / "india_states.geojson", encoding="utf-8") as fh:
        return json.load(fh)


def state_quarter():
    """One row per state and quarter: value, count, users and merchants."""
    tx = load("map_transaction").groupby(KEYS + ["period"], as_index=False)[["count", "amount"]].sum()
    for name, col in (("aggregated_user", "users"), ("aggregated_merchant", "merchants")):
        side = load(name)[KEYS + ["registered_count"]].rename(columns={"registered_count": col})
        tx = tx.merge(side, on=KEYS, how="left", validate="one_to_one")
    return tx
