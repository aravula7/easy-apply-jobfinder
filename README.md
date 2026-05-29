# Easy Apply JobFinder

A Streamlit-based job search dashboard that fetches and filters **Easy Apply** jobs from:

* LinkedIn
* Indeed

using `python-jobspy`.

The application is optimized for:

* F1 STEM OPT candidates
* AI/ML/Data/Python roles
* Remote and U.S.-based opportunities
* Visa-friendly jobs
* Fast filtering of irrelevant postings

---

# Features

## Supported Sources

### LinkedIn

* Easy Apply filtering
* Public job-page enrichment
* Remote/U.S. job support

### Indeed

* Easy Apply filtering
* Structured job extraction
* Fast scraping

---

# Smart Filtering Engine

The app uses a layered filtering strategy.

A job is kept only if:

```text
(
    Python exists
    OR SQL + dbt exists
    OR Power BI / Tableau exists
)
AND
Strong keyword threshold passes
AND
Visa rejection keywords do NOT exist
AND
Clearance/citizenship restrictions do NOT exist
```

---

# Core Skill Matching

## Required Core Logic

A job must contain at least one of:

* Python

OR

* SQL + dbt together

OR

* Power BI
* Tableau

---

# Strong Keyword Matching

Additional strong keywords improve relevance.

Examples:

* Java
* Spring Boot
* AWS
* Kafka
* Airflow
* Snowflake
* Databricks
* Spark
* PySpark
* Machine Learning
* AI
* NLP
* LLM
* Generative AI
* Data Engineering
* ETL
* REST API
* Microservices
* Docker
* Kubernetes
* MongoDB
* PostgreSQL

---

# Visa & Sponsorship Filtering

Automatically rejects jobs containing phrases such as:

* No sponsorship
* Sponsorship unavailable
* Must be authorized without sponsorship
* US Citizen only
* Green Card only
* No OPT/CPT
* H1B transfer only
* EAD not accepted
* Security clearance required
* TS/SCI
* Public Trust

Positive sponsorship signals are also detected:

* H1B sponsorship
* OPT
* STEM OPT
* CPT
* Visa sponsorship available

---

# Experience Filtering

Automatically extracts years of experience from descriptions.

Examples detected:

* 5+ years
* minimum 4 years
* 2-4 years
* 3 years experience

Default behavior:

* Reject jobs requiring more than 5 years experience

Special handling:

* If a posting says:

  * "Masters or PhD"
  * AND required experience is under 5 years
  * Then the job is allowed

---

# Job Type Filtering

Supported options:

* Full-time or Contract
* Full-time only
* Contract only
* No Preference

## Important

### Full-time or Contract

Keeps:

* Full-time jobs
* Contract jobs

Rejects:

* Internship
* Part-time
* Temporary roles

### No Preference

Disables job-type filtering completely.

---

# Location Filtering

Automatically excludes jobs from:

* Washington DC
* Maryland (MD)
* Virginia (VA)

Useful for avoiding:

* clearance-heavy jobs
* federal contracting roles

---

# Excluded Keywords

Automatically rejects jobs containing keywords such as:

* Principal
* Staff
* Security
* Platform

Description-level exclusions:

* PhD-heavy roles
* Clearance-heavy roles

---

# Excluded Companies

Default exclusions:

* DataAnnotation
* Indeed
* Humana
* TCS

Custom exclusions supported from UI.

---

# LinkedIn Description Enrichment

LinkedIn often returns incomplete descriptions through JobSpy.

This application automatically fixes that issue.

## How It Works

If LinkedIn returns:

```text
Description = EMPTY
```

the app:

1. Opens the public LinkedIn job URL
2. Reads the visible job-page text
3. Extracts description content
4. Runs filtering again using enriched text

This dramatically improves:

* Python detection
* SQL detection
* Experience parsing
* Visa keyword parsing

---

# Streamlit UI Features

## Global Shared Filters

One shared configuration controls both:

* LinkedIn
* Indeed

---

# Search Terms

Supports:

* Multiple default search terms
* Custom search terms
* Dynamic add/remove

Examples:

* machine learning engineer
* ai engineer
* ai ml engineer
* data analyst
* business intelligence analyst
* python developer
* software engineer

---

# Results Logic

`RESULTS_WANTED` means:

```text
Desired FILTERED jobs count
```

NOT raw jobs count.

The application keeps fetching more jobs until:

* enough filtered jobs are found
  OR
* safety fetch limits are reached

This prevents:

```text
Fetch 100 raw jobs
→ only 4 survive filtering
```

---

# Tech Stack

* Python
* Streamlit
* pandas
* python-jobspy
* requests
* BeautifulSoup

---

# Project Structure

```text
.
├── streamlit_easy_apply_app_v7.py
├── requirements.txt
├── logo.svg
└── README.md
```

---

# Installation

## Clone Repository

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
streamlit run streamlit_easy_apply_app_v7.py
```

---

# Deploy to Streamlit Community Cloud

## Upload to GitHub

Push:

* streamlit_easy_apply_app_v7.py
* requirements.txt
* logo.svg
* README.md

---

## Deploy

Go to:

```text
https://share.streamlit.io
```

Then:

1. Connect GitHub repository
2. Select:

   * branch
   * app file
3. Deploy

App entrypoint:

```text
streamlit_easy_apply_app_v7.py
```

---

# Example Workflow

1. Select search terms
2. Choose:

   * Full-time or Contract
   * Full-time only
   * Contract only
3. Set:

   * experience limit
   * keyword threshold
4. Run LinkedIn or Indeed search
5. Download filtered CSV results

---

# Notes

## LinkedIn Limitations

LinkedIn may:

* hide descriptions
* throttle requests
* return incomplete metadata

The enrichment system partially fixes this.

---

# Disclaimer

This project is intended for:

* educational purposes
* personal job search automation

Please respect:

* LinkedIn Terms of Service
* Indeed Terms of Service
* rate limits
* robots policies

---

# Future Improvements

Potential future features:

* Resume-job semantic matching
* ATS scoring
* AI ranking
* Resume auto-selection
* Cover-letter generation
* PostgreSQL storage
* Scheduled scraping
* Email alerts
* OpenAI-powered fit scoring

---

# License

MIT License
