# Easy Apply Job Finder

A Streamlit-based job search dashboard that fetches and filters **Easy Apply** jobs from:

* LinkedIn
* Indeed

using `python-jobspy`.

The app is optimized for:

* F1 STEM OPT candidates
* AI/ML/Data/Python roles
* Remote or U.S.-based jobs
* Visa-friendly opportunities
* Fast filtering of irrelevant postings

---

# Features

## Supported Sources

* LinkedIn Easy Apply
* Indeed Easy Apply

---

# Smart Filtering System

The application automatically filters jobs based on:

## Core Match Logic

A job is kept if it contains:

* Python

OR

* SQL + dbt

OR

* Power BI / Tableau

AND

* At least N strong keyword matches

AND

* No sponsorship rejection phrases

AND

* No citizenship / clearance restrictions

---

# Visa & Sponsorship Filtering

Automatically rejects jobs containing phrases such as:

* No sponsorship
* Must be authorized without sponsorship
* US Citizen only
* Green Card only
* Security clearance required
* TS/SCI
* Public Trust
* Clearance required

Positive signals are also detected:

* H1B sponsorship
* OPT
* STEM OPT
* CPT
* Sponsorship available

---

# Experience Filtering

Supports automatic experience detection from job descriptions.

Examples detected:

* 3+ years
* 5 years of experience
* minimum 4 years
* 2-4 years

Default behavior:

* Reject jobs requiring more than 5 years experience

---

# Job Type Filtering

Supports:

* Full-time only
* Contract only
* Both Full-time and Contract

Automatically excludes:

* Internship
* Part-time
* Temporary roles

---

# Location Filtering

Automatically excludes jobs from:

* Washington DC
* Maryland (MD)
* Virginia (VA)

Useful for avoiding clearance-heavy government contracting jobs.

---

# Additional Filtering

Excludes:

* Principal roles
* Staff roles
* Platform roles
* Security-heavy jobs
* Mechanical/Electrical/Civil roles
* Healthcare roles if unwanted
* Specific companies

---

# Streamlit UI Features

## Shared Global Filters

* Search terms
* Remote toggle
* Experience limit
* Strong keyword threshold
* Job type selection
* Sponsorship filtering
* Excluded companies
* Advanced keyword configuration

---

# Dynamic Search Terms

You can:

* Select default search terms
* Add custom search terms
* Combine multiple search terms

Examples:

* machine learning engineer
* ai engineer
* analytics engineer
* data analyst
* business intelligence analyst
* python developer
* software engineer

---

# Filtered Results Target

`RESULTS_WANTED` means:

> Number of filtered jobs desired

The application keeps fetching additional raw jobs until:

* enough filtered jobs are found
* OR safety fetch limits are reached

This avoids situations where:

* 100 raw jobs become only 5 filtered jobs

---

# Tech Stack

* Python
* Streamlit
* pandas
* python-jobspy

---

# Project Structure

```text
.
├── streamlit_easy_apply_app_v5.py
├── requirements.txt
├── logo.svg
└── README.md
```

---

# Installation

## Clone Repo

```bash
git clone <your_repo_url>
cd <repo_name>
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Locally

```bash
streamlit run streamlit_easy_apply_app_v5.py
```

---

# Deploy to Streamlit Community Cloud

## Push to GitHub

Upload:

* streamlit_easy_apply_app_v5.py
* requirements.txt
* logo.svg
* README.md

---

## Deploy

1. Go to:
   https://share.streamlit.io

2. Connect GitHub repo

3. Select:

```text
streamlit_easy_apply_app_v5.py
```

4. Deploy

---

# Notes

## LinkedIn

Uses JobSpy Easy Apply scraping.

Some LinkedIn jobs may not expose:

* job type
* experience
* description

depending on rate limits or source limitations.

---

## Indeed

Indeed generally returns cleaner structured data compared to LinkedIn.

---

# Disclaimer

This project is intended for:

* personal job search automation
* educational purposes

Please respect:

* LinkedIn Terms of Service
* Indeed Terms of Service
* rate limits
* robots policies

---

# Future Improvements

Potential future additions:

* Resume matching score
* Automatic resume selection
* AI-generated job fit analysis
* Cover letter generation
* Email alerts
* PostgreSQL storage
* Streamlit authentication
* Scheduler / cron jobs
* ATS scoring
* Semantic vector matching
* OpenAI-powered ranking
