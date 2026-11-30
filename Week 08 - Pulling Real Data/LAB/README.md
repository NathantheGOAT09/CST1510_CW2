# CST1510_CW2 — Week 8

This project fetches public repository data from the Python organisation's GitHub API
and saves a cleaned CSV file to `DATA/raw.csv`.

## Setup

Create and activate a virtual environment, then install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run

From this project folder:

```bash
python fetch_data.py
```

The script creates `DATA/` if necessary and writes `DATA/raw.csv`.

## Data fields

- `name`: repository name
- `language`: main programming language (may be blank for some repositories)
- `stars`: GitHub stars
- `forks`: number of forks
- `open_issues`: open issues count
- `size_kb`: repository size in KB
- `created_at`: repository creation timestamp

The script uses the public GitHub API and does not require an API key.
