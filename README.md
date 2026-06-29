# Easy Apply JobFinder

A Streamlit application for finding LinkedIn and Indeed jobs through `python-jobspy`, filtering them against a targeted AI/ML, data, analytics, Python, SQL/dbt, and BI profile, and exporting filtered and rejected-debug CSV files.

This README reflects the current project stage:

- Main app: `streamlit_easy_apply_app.py`
- Dependencies: `requirements.txt`
- Optional JD collector: `indeed_jd_collector_jobspy_v2.py`

---

## 1. Project Purpose

The app is built to reduce job-search noise. It searches job boards, applies strict filters, and exports only jobs that are more likely to match your target roles.

Current goals:

1. Search LinkedIn and Indeed through JobSpy.
2. Prefer Easy Apply jobs.
3. Limit jobs by posted-date window.
4. Keep only relevant jobs for Python, AI/ML, data, analytics, SQL/dbt, or BI.
5. Remove noisy jobs such as DevOps, SRE, support, admin, security-clearance, federal, QA, marketing, sales, and unrelated engineering roles.
6. Remove jobs with bad sponsorship, visa, clearance, citizenship, or location restrictions.
7. Export filtered jobs and rejected-debug jobs.
8. Optionally collect Indeed job descriptions into one combined file.

---

## 2. Current Files

### Required

```text
streamlit_easy_apply_app.py
requirements.txt
```

### Optional

```text
logo.svg
indeed_jd_collector_jobspy_v2.py
```

`logo.svg` is optional. If it exists, the app displays it in the header. If not, the app still runs normally.

---

## 3. Dependencies

The uploaded `requirements.txt` currently contains:

```text
streamlit
pandas
python-jobspy
```

The current app also imports:

```text
requests
beautifulsoup4
```

Recommended install:

```bash
pip install streamlit pandas python-jobspy requests beautifulsoup4
```

Or install the existing requirements first:

```bash
pip install -r requirements.txt
pip install requests beautifulsoup4
```

Recommended update to `requirements.txt`:

```text
streamlit
pandas
python-jobspy
requests
beautifulsoup4
```

---

## 4. Run Locally

From the folder containing the app:

```bash
streamlit run streamlit_easy_apply_app.py
```

Then open the local Streamlit URL shown in the terminal, usually:

```text
http://localhost:8501
```

---

## 5. Streamlit Cloud Deployment

Push these files to GitHub:

```text
streamlit_easy_apply_app.py
requirements.txt
logo.svg   # optional
```

In Streamlit Community Cloud, set the app entry file to:

```text
streamlit_easy_apply_app.py
```

If deployment fails due to missing packages, update `requirements.txt` to include:

```text
requests
beautifulsoup4
```

---

## 6. Supported Sources

The app currently supports two tabs:

```text
LinkedIn
Indeed
```

Both use `python-jobspy`.

The app does not currently use:

```text
Glassdoor
Selenium
Playwright
browser automation for the main app
manual job-page scraping for the main app
```

---

## 7. Default Search Terms

The app starts with these default search terms:

```text
machine learning engineer
ai engineer
ai ml engineer
genai engineer
llm engineer
rag engineer
applied machine learning engineer
ml engineer
data scientist
data engineer
analytics engineer
data analyst
business intelligence analyst
python developer
software engineer
```

You can add terms in the sidebar using:

```text
Add custom search terms, one per line or comma-separated
```

Custom terms are automatically added to the selectable search terms and selected by default.

---

## 8. Sidebar Settings

### Location

Default:

```text
United States
```

Examples:

```text
Remote
Texas
Houston, TX
Dallas, TX
United States
```

### Results Wanted

The app caps final output at:

```text
5000
```

Important:

```text
RESULTS_WANTED is a maximum final filtered count, not a guarantee.
If 5000 is requested but only 100 jobs pass all filters, the CSV contains 100 jobs.
```

### Days Old

The app uses calendar-day filtering:

```text
DAYS_OLD = 0 -> today only
DAYS_OLD = 1 -> today and previous 1 calendar day
DAYS_OLD = 3 -> today and previous 3 calendar days
```

Example:

```text
Today = June 8, 2026
DAYS_OLD = 0 -> June 8 only
DAYS_OLD = 1 -> June 8 and June 7
DAYS_OLD = 3 -> June 8, June 7, June 6, June 5
```

### Date Timezone

Default:

```text
America/Chicago
```

This is Central Time and handles CST/CDT automatically.

---

## 9. Easy Apply Handling

### LinkedIn

When LinkedIn Easy Apply is enabled, the app asks JobSpy for Easy Apply jobs.

LinkedIn unknown Easy Apply metadata is treated strictly. If Easy Apply cannot be verified, the job can be rejected.

### Indeed

Indeed was the hardest part of the current stage.

Observed issue:

```text
JobSpy can search Indeed with easy_apply=True, but returned rows often do not include reliable row-level Easy Apply metadata.
```

Because of this, the app now has:

```text
Indeed Easy Apply verification mode
```

Options:

```text
JobSpy filter only
Strict metadata only
```

#### JobSpy filter only

Recommended default.

Behavior:

```text
If Indeed easy_apply=True was used and row metadata is UNKNOWN,
accept the job as ASSUMED_FROM_JOBSPY_EASY_APPLY_FILTER.
```

Pros:

```text
Keeps more real Apply-with-Indeed jobs.
```

Cons:

```text
May allow some non-Easy-Apply leakage if JobSpy or Indeed returns bad rows.
```

#### Strict metadata only

Behavior:

```text
Only keeps jobs where metadata explicitly confirms Easy Apply.
UNKNOWN rows are rejected.
```

Pros:

```text
Cleaner Easy Apply verification.
```

Cons:

```text
Can reject real Apply-with-Indeed jobs because JobSpy may omit the metadata.
```

Current recommendation:

```text
Use JobSpy filter only for Indeed.
Use rejected debug CSV and manual review for suspicious rows.
```

---

## 10. Job Type Filter

Options:

```text
Full-time or Contract
Full-time only
Contract only
No Preference
```

Default:

```text
Full-time or Contract
```

Important behavior:

```text
Unknown job_type is allowed because JobSpy often does not return job_type.
Part-time, internship, temporary, etc. are rejected when detected.
```

---

## 11. Core Match Rule

A job must pass one of these:

```text
Python
OR
SQL + dbt
OR
Power BI/Tableau
```

There is no high-keyword override at this stage. Keyword hits are used as scoring/debug information only.

### Python Rule

Python is accepted if it appears as a real skill or requirement.

The app tries to reject Python-only weak contexts such as:

```text
not required
optional
nice to have
bonus
preferred only
familiarity
exposure
```

### SQL + dbt Rule

The job passes if both are found:

```text
sql
dbt
```

### BI Rule

The job passes if it contains:

```text
power bi
powerbi
tableau
```

---

## 12. Strong Keyword Filter

The app counts strong keyword hits from a large list including:

```text
python
sql
dbt
power bi
tableau
machine learning
ai
genai
llm
rag
langchain
openai
pytorch
tensorflow
spark
databricks
snowflake
airflow
kafka
aws
docker
kubernetes
terraform
healthcare
claims
hipaa
edi
react
node
java
azure
gcp
analytics
```

Default minimum:

```text
MIN_STRONG_KEYWORD_HITS = 3
```

If a job has fewer hits, it is rejected.

---

## 13. Experience Filter

Default maximum required experience:

```text
5 years
```

The app tries to detect required candidate experience and ignore unrelated numbers.

Ignored contexts include:

```text
preferred years
nice-to-have years
bonus years
company has 10 years of experience
team has combined years of experience
```

Example rejection:

```text
requires 8+ years
```

Unknown experience is allowed by default.

---

## 14. Visa and Sponsorship Filtering

The app rejects hard restriction phrases such as:

```text
no sponsorship
will not sponsor
cannot sponsor
without sponsorship
no visa sponsorship
no OPT
OPT not accepted
no CPT
CPT not accepted
must be US citizen
green card only
citizens only
```

The app also recognizes positive phrases such as:

```text
visa sponsorship available
will sponsor
sponsorship may be considered
US citizenship/visa not required
```

Important:

```text
Plain "must be authorized to work in the United States" is not rejected by itself.
```

The app rejects when the job clearly says sponsorship is unavailable or work authorization must be without sponsorship.

---

## 15. Clearance and Citizenship Filtering

The app rejects clearance-heavy and citizenship-only jobs using phrases like:

```text
security clearance
secret clearance
top secret
TS/SCI
public trust
US citizen
US citizenship required
green card required
permanent resident only
```

---

## 16. Location Filtering

Default excluded locations include:

```text
Washington, DC
District of Columbia
Maryland
Virginia
Arlington, VA
Alexandria, VA
McLean, VA
Tysons, VA
Reston, VA
Herndon, VA
Fairfax, VA
Bethesda, MD
Rockville, MD
Silver Spring, MD
College Park, MD
```

The logic tries not to falsely reject:

```text
Washington State
Seattle, WA
Sunnyvale, CA
```

---

## 17. Company Exclusions

Default excluded companies:

```text
DataAnnotation
Indeed
Humana
TCS
Infosys
Capgemini
Tata Consultancy Services
NavitasPartners
FutureSight
CLEAR
Tiger Analytics
Polaris Wireless
```

You can edit this list in Advanced keyword filters.

---

## 18. Title Exclusions

The app uses title-only exclusions for roles like:

```text
staff
principal
director
vp
manager
lead
mechanical engineer
electrical engineer
civil engineer
hardware engineer
security engineer
sales
devops
sre
site reliability
qa
tester
technical support
marketing
recruiter
teacher
instructor
admin
administrator
support
designer
mobile
frontend engineer
server engineer
bioinformatics
```

These are title-only so descriptions do not accidentally trigger broad title filters.

---

## 19. Output Files

Each source tab can export:

```text
<source>_easy_apply_filtered.csv
<source>_rejected_debug.csv
```

Examples:

```text
indeed_easy_apply_filtered.csv
indeed_rejected_debug.csv
linkedin_easy_apply_filtered.csv
linkedin_rejected_debug.csv
```

### Filtered CSV Columns

Typical columns:

```text
source
search_term
title
company
location
date_posted
job_type
easy_apply_status
experience_years_detected
job_url
strong_keyword_hits
strong_keywords_found
sponsorship_status
sponsorship_reason
is_remote
rejection_reason
description
```

### Rejected Debug CSV

Use this to understand why jobs were removed.

Important columns:

```text
rejection_reason
easy_apply_status
strong_keyword_hits
experience_years_detected
sponsorship_status
sponsorship_reason
```

---

## 20. Known Indeed Limitation

The current stage tested multiple approaches for Indeed JD and Easy Apply verification:

```text
requests public page scraping
Playwright browser scraping
Indeed public page button text detection
JobSpy re-search by title/company
```

Direct page scraping and Playwright were unreliable because Indeed can block, redirect, hide content, or dynamically render content.

Current practical approach:

```text
Use JobSpy for Indeed search.
Use JobSpy filter only mode for Indeed Easy Apply.
Use JobSpy re-search for JD collection.
```

---

## 21. Indeed JD Collector

Optional utility:

```text
indeed_jd_collector_jobspy_v2.py
```

Purpose:

```text
Read a CSV/TSV containing Indeed job URLs.
Extract the Indeed jk from job_url.
Search Indeed again through JobSpy using title/company.
Match returned rows back to the original job.
Collect descriptions into one Markdown and CSV.
```

This was created because direct Indeed URL scraping returned 0/40 JDs, while JobSpy re-search extracted 30/40 JDs in testing.

### Install

```bash
pip install pandas python-jobspy
```

### Run

```bash
python3 indeed_jd_collector_jobspy_v2.py --input indeed_easy_apply_filtered.csv
```

### Outputs

```text
indeed_jds_combined.md
indeed_jds_extracted.csv
indeed_jds_failed.csv
```

### Retry Only Failed Rows

```bash
python3 indeed_jd_collector_jobspy_v2.py \
  --input indeed_jds_failed.csv \
  --output retry_jds_combined.md \
  --csv-output retry_jds_extracted.csv \
  --failed-output retry_jds_failed.csv
```

### Aggressive Retry

```bash
python3 indeed_jd_collector_jobspy_v2.py \
  --input indeed_jds_failed.csv \
  --results-per-search 100 \
  --min-fuzzy-score 0.65 \
  --no-hours-old \
  --output retry_jds_combined.md \
  --csv-output retry_jds_extracted.csv \
  --failed-output retry_jds_failed.csv
```

---

## 22. Recommended Workflow

### Step 1: Run the app

```bash
streamlit run streamlit_easy_apply_app.py
```

### Step 2: Use recommended settings

```text
Source: Indeed
DAYS_OLD: 1 or 3
Date timezone: America/Chicago
RESULTS_WANTED: up to 5000
Indeed easy_apply: True
Indeed Easy Apply verification mode: JobSpy filter only
Allowed job type: Full-time or Contract
MIN_STRONG_KEYWORD_HITS: 3
Maximum required experience years: 5
```

### Step 3: Download filtered CSV

```text
indeed_easy_apply_filtered.csv
```

### Step 4: Download rejected debug CSV

```text
indeed_rejected_debug.csv
```

### Step 5: Collect JDs

```bash
python3 indeed_jd_collector_jobspy_v2.py --input indeed_easy_apply_filtered.csv
```

### Step 6: Retry failed JDs

```bash
python3 indeed_jd_collector_jobspy_v2.py \
  --input indeed_jds_failed.csv \
  --results-per-search 100 \
  --min-fuzzy-score 0.65 \
  --no-hours-old
```

---

## 23. Troubleshooting

### No jobs found

Try:

```text
Increase DAYS_OLD
Lower MIN_STRONG_KEYWORD_HITS
Use broader search terms
Use No Preference for job type
Use JobSpy filter only for Indeed Easy Apply
```

### Too many bad jobs

Try:

```text
Increase MIN_STRONG_KEYWORD_HITS
Add title exclusions
Add excluded companies
Use Strict metadata only for Indeed
Lower maximum experience years
```

### Old jobs appear

Check:

```text
DAYS_OLD
Date timezone
date_posted
rejected debug date reasons
```

The app applies its own date filter after JobSpy returns rows.

### Indeed Easy Apply leakage

Use:

```text
Strict metadata only
```

But this may reject real Apply-with-Indeed jobs when JobSpy metadata is missing.

### JD collector misses rows

Retry using:

```bash
python3 indeed_jd_collector_jobspy_v2.py \
  --input indeed_jds_failed.csv \
  --results-per-search 100 \
  --min-fuzzy-score 0.65 \
  --no-hours-old
```

If it still fails, the job may be expired, removed, no longer searchable, or missing a returned description.

---

## 24. Known Tradeoffs

### Indeed Easy Apply

There is a tradeoff:

```text
JobSpy filter only = better recall, possible leakage
Strict metadata only = better precision, possible false rejects
```

Recommended current setting:

```text
JobSpy filter only
```

### JD extraction

There is no perfect direct Indeed JD extraction method without relying on JobSpy or manual browser access.

Current best option:

```text
JobSpy re-search by title/company and match by jk/fuzzy title/company.
```

### Date filtering

JobSpy date filtering can be imperfect, so the app also performs post-filtering based on `date_posted`.

---

## 25. Suggested Future Improvements

Potential next upgrades:

1. Add a summary panel showing top rejection reasons.
2. Add a suspicious rows CSV for manual review.
3. Add a company frequency report.
4. Add fuzzy duplicate detection across locations.
5. Add JD collection directly into Streamlit.
6. Add merge utility for `indeed_jds_extracted.csv` and retry outputs.
7. Add saved filter profiles.
8. Add unit tests for date filtering, Easy Apply status, and title exclusions.
9. Add a run log file.
10. Add source-specific tuning for Indeed vs LinkedIn.

---

## 26. Quick Commands

Install:

```bash
pip install -r requirements.txt
pip install requests beautifulsoup4
```

Run app:

```bash
streamlit run streamlit_easy_apply_app.py
```

Collect Indeed JDs:

```bash
python3 indeed_jd_collector_jobspy_v2.py --input indeed_easy_apply_filtered.csv
```

Aggressive failed-JD retry:

```bash
python3 indeed_jd_collector_jobspy_v2.py \
  --input indeed_jds_failed.csv \
  --results-per-search 100 \
  --min-fuzzy-score 0.65 \
  --no-hours-old
```
