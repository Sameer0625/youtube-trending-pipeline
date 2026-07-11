# Real-Time YouTube Trending Data Pipeline

## Project Overview

This project builds an end-to-end data pipeline that collects YouTube Trending Videos using the YouTube Data API, processes the data with Python, stores it in PostgreSQL running inside Docker, and prepares it for analytics and dashboarding.

---

## Tech Stack

- Python
- YouTube Data API v3
- Pandas
- PostgreSQL
- Docker
- SQL
- Power BI (Planned)
- Google Cloud Storage (Planned)

---

## Project Workflow

YouTube Data API
↓

fetch_data.py
↓

raw/trending.json
↓

etl.py
↓

processed/trending.csv
↓

load_to_postgres.py
↓

PostgreSQL

---

## Folder Structure

```text
youtube-trending-pipeline/

docs/
processed/
raw/
scripts/
sql/
requirements.txt
README.md
```

## Current Features

- Fetch trending videos using YouTube Data API
- Convert JSON into CSV
- Load data into PostgreSQL
- SQL analysis queries
- Dockerized PostgreSQL database

---

## Future Improvements

- Historical data collection
- Google Cloud Storage integration
- Power BI Dashboard
- Pipeline Automation
- GitHub Actions