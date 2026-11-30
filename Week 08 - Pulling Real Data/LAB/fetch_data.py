"""
fetch_data.py - Week 8: fetch GitHub organisation repositories and save DATA/raw.csv.

Run from the CST1510_CW2 folder:
    python fetch_data.py
"""

from pathlib import Path

import pandas as pd
import requests

# GitHub's public API: Python organisation repositories
URL = "https://api.github.com/orgs/python/repos"
PARAMS = {"per_page": 100}
RECORDS_KEY = None  # GitHub returns a list of repository records

RENAME = {
    "name": "name",
    "language": "language",
    "stargazers_count": "stars",
    "forks_count": "forks",
    "open_issues_count": "open_issues",
    "size": "size_kb",
    "created_at": "created_at",
}
KEEP = [
    "name",
    "language",
    "stars",
    "forks",
    "open_issues",
    "size_kb",
    "created_at",
]
MUST_HAVE = ["name"]

RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"


def get_data(url, params):
    """Ask the API for data. Return the JSON reply, or None if it fails."""
    try:
        response = requests.get(
            url,
            params=params,
            headers={"Accept": "application/vnd.github+json"},
            timeout=20,
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("Could not get the data:", error)
        return None


def make_table(data, records_key):
    """Convert the JSON records into a pandas DataFrame."""
    records = data[records_key] if records_key else data
    return pd.json_normalize(records, sep="_")


def tidy_data(df):
    """Rename, select and clean the columns required for the project."""
    df = df.rename(columns=RENAME)
    df = df[KEEP]
    df = df.dropna(subset=MUST_HAVE)
    return df


def save_data(df, path):
    """Create the destination folder and save the DataFrame as CSV."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows to {path}")


if __name__ == "__main__":
    data = get_data(URL, PARAMS)
    if data is not None:
        table = make_table(data, RECORDS_KEY)
        tidy = tidy_data(table)
        print(tidy.head())
        save_data(tidy, RAW_FILE)
