"""
test_filter_edge_cases.py

Purpose:
- Extra edge-case tests after the base 24 test cases passed.
- Focuses on remaining real-world gaps:
  1. AI Platform Engineer should be allowed if platform title exclusion is removed.
  2. ML Platform Engineer with SRE/DevOps-heavy content should reject.
  3. Product Manager / Sales / Consultant / Customer Success false positives should reject.
  4. Visa wording edge cases.
  5. Experience parsing edge cases.
  6. Washington State vs Washington DC location edge cases.
  7. Contract-to-hire / part-time / internship job type behavior.

IMPORTANT:
- Before running this, update APP_FILE if needed.
- If you want "AI Platform Engineer" to pass, remove "platform" from TITLE_EXCLUDE_KEYWORDS_DEFAULT
  in your Streamlit app file before running this test.

Run:
    python3 test_filter_edge_cases.py

Generated:
    edge_cases_input.csv
    edge_cases_accepted.csv
    edge_cases_rejected.csv
    edge_cases_summary.csv
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pandas as pd


APP_FILE = "streamlit_easy_apply_app.py"


def load_app_module(app_file: str):
    app_path = Path(app_file)

    if not app_path.exists():
        raise FileNotFoundError(
            f"Cannot find {app_file}. Put this test file in the same folder as {app_file}, "
            f"or update APP_FILE at the top of test_filter_edge_cases.py."
        )

    spec = importlib.util.spec_from_file_location("job_app_edge", app_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load module spec for {app_file}")

    app = importlib.util.module_from_spec(spec)

    # Required for @dataclass on Python 3.14+
    sys.modules["job_app_edge"] = app

    spec.loader.exec_module(app)
    return app


app = load_app_module(APP_FILE)


def safe_text(value) -> str:
    if value is None:
        return ""

    try:
        if pd.isna(value):
            return ""
    except Exception:
        pass

    return str(value)


def make_job(case_id: str, title, company, location, job_type, description):
    return app.JobRecord(
        source="edge-test",
        search_term="edge-case",
        title=safe_text(title),
        company=safe_text(company),
        location=safe_text(location),
        date_posted="2026-05-30",
        job_url=f"https://example.com/edge-jobs/{case_id}",
        description=safe_text(description).strip(),
        job_type=safe_text(job_type),
        compensation="",
        is_remote="",
    )


EXPECTED = {
    # Platform decisions
    "EC01": "ACCEPT",  # AI Platform Engineer should pass after you remove "platform" from title exclusions.
    "EC02": "REJECT",  # ML Platform Engineer too SRE/DevOps-heavy.
    "EC03": "ACCEPT",  # Data Platform Engineer should pass.
    "EC04": "REJECT",  # SRE title should reject.
    "EC05": "REJECT",  # DevOps title should reject.

    # High-match false positives
    "EC06": "REJECT",  # AI Product Manager.
    "EC07": "REJECT",  # Sales Engineer.
    "EC08": "REJECT",  # Technical Account Manager / Customer Success.
    "EC09": "REJECT",  # Solutions Consultant.
    "EC10": "ACCEPT",  # Hands-on Solutions Engineer with backend/AI may be OK if title not excluded.

    # Visa wording
    "EC11": "ACCEPT",  # must be authorized to work in US, no sponsorship restriction.
    "EC12": "REJECT",  # will not transfer H1B / no sponsorship.
    "EC13": "ACCEPT",  # sponsorship may be considered.
    "EC14": "REJECT",  # No C2C only? Here we mark reject because user wants employable F1 path; adjust if needed.
    "EC15": "ACCEPT",  # W2 only with sponsorship available should pass.

    # Experience parsing
    "EC16": "REJECT",  # 5-7 years should reject because max is 7.
    "EC17": "REJECT",  # 3 to 6 years should reject because max is 6.
    "EC18": "ACCEPT",  # Preferred 8 years but required 3 years. Current parser may fail this; useful edge case.
    "EC19": "ACCEPT",  # Company has 10 years experience, candidate 3 years. Current parser may fail this.
    "EC20": "ACCEPT",  # Bachelor's + 2 or Master's + 0.

    # Location
    "EC21": "ACCEPT",  # Seattle, WA should not be rejected.
    "EC22": "ACCEPT",  # Washington State should not be rejected.
    "EC23": "REJECT",  # Washington, DC should reject.
    "EC24": "REJECT",  # Remote in VA only should reject.
    "EC25": "ACCEPT",  # Remote EST hours should not automatically reject.

    # Job type
    "EC26": "ACCEPT",  # Contract-to-hire; decide if you want this.
    "EC27": "REJECT",  # Internship.
    "EC28": "REJECT",  # Part-time.
    "EC29": "ACCEPT",  # Full-time, Contract.
    "EC30": "ACCEPT",  # Missing job type.
}


TEST_CASES = [
    # -----------------------------
    # Platform title edge cases
    # -----------------------------
    make_job(
        "EC01",
        "AI Platform Engineer",
        "GoodAIPlatform",
        "Remote",
        "Full-time",
        """
        Build AI platform capabilities for LLM applications, RAG services, agentic AI workflows,
        FastAPI services, Python APIs, AWS, Docker, Kubernetes, REST APIs, LangChain, vector search.
        3+ years experience. Visa sponsorship available.
        """,
    ),
    make_job(
        "EC02",
        "ML Platform Engineer",
        "InfraHeavyML",
        "Remote",
        "Full-time",
        """
        Own Kubernetes clusters, Terraform modules, observability, CI/CD, Linux, SRE runbooks,
        on-call rotations, incident response, Prometheus, Grafana, ArgoCD, Helm, platform reliability.
        ML workload support is optional. Python scripting preferred.
        4+ years experience.
        """,
    ),
    make_job(
        "EC03",
        "Data Platform Engineer",
        "GoodDataPlatform",
        "Remote",
        "Full-time",
        """
        Build data platform pipelines using Python, Spark, Databricks, Airflow, Snowflake,
        data warehouse modeling, ETL, data quality, AWS, SQL, Kafka.
        4 years experience.
        """,
    ),
    make_job(
        "EC04",
        "Site Reliability Engineer",
        "SREBad",
        "Remote",
        "Full-time",
        """
        Kubernetes, Terraform, Prometheus, Grafana, incident response, on-call, Linux, Python scripting.
        """,
    ),
    make_job(
        "EC05",
        "DevOps Engineer",
        "DevOpsBad",
        "Remote",
        "Full-time",
        """
        Kubernetes, Terraform, Jenkins, CI/CD, Linux, infrastructure, AWS, Python scripting.
        """,
    ),

    # -----------------------------
    # High-match false positives
    # -----------------------------
    make_job(
        "EC06",
        "AI Product Manager",
        "PMBad",
        "Remote",
        "Full-time",
        """
        Own roadmap for AI platform, analytics dashboards, customer interviews, GTM strategy,
        SQL, APIs, LLM concepts, cloud, data products, stakeholder management.
        """,
    ),
    make_job(
        "EC07",
        "Sales Engineer - Data Platform",
        "SalesBad",
        "Remote",
        "Full-time",
        """
        Present demos for AI, data platform, cloud, dashboards, SQL, APIs, analytics,
        support revenue teams, manage prospects, prepare technical sales materials.
        """,
    ),
    make_job(
        "EC08",
        "Technical Account Manager - Analytics",
        "TAMBad",
        "Remote",
        "Full-time",
        """
        Manage enterprise customer accounts, dashboards, analytics, data pipelines, SQL,
        cloud, APIs, coordinate support, adoption, renewals, and escalations.
        """,
    ),
    make_job(
        "EC09",
        "Solutions Consultant - AI Analytics",
        "ConsultantBad",
        "Remote",
        "Full-time",
        """
        Consult customers on AI, analytics, dashboards, data warehouse, SQL, APIs,
        prepare proposals and workshops. Limited hands-on engineering.
        """,
    ),
    make_job(
        "EC10",
        "Solutions Engineer - GenAI Backend",
        "SolutionsEngineerMaybe",
        "Remote",
        "Full-time",
        """
        Hands-on coding role building GenAI backend integrations using Python, FastAPI,
        REST APIs, LangChain, RAG, AWS, Docker, SQL, customer-facing prototypes.
        3+ years experience.
        """,
    ),

    # -----------------------------
    # Visa wording edge cases
    # -----------------------------
    make_job(
        "EC11",
        "Python Backend Engineer",
        "AuthorizedOK",
        "Remote",
        "Full-time",
        """
        Python, FastAPI, AWS, Docker, SQL, REST APIs.
        Candidate must be authorized to work in the United States.
        This posting does not say without sponsorship.
        3+ years experience.
        """,
    ),
    make_job(
        "EC12",
        "Data Engineer",
        "H1BTransferBad",
        "Remote",
        "Full-time",
        """
        Python, Spark, Kafka, Databricks, Airflow, AWS.
        Employer will not transfer H1B and will not sponsor work authorization now or in the future.
        """,
    ),
    make_job(
        "EC13",
        "Machine Learning Engineer",
        "MaybeSponsorOK",
        "Remote",
        "Full-time",
        """
        Python, machine learning, PyTorch, AWS, MLflow, model serving, FastAPI.
        Sponsorship may be considered for qualified candidates.
        4+ years experience.
        """,
    ),
    make_job(
        "EC14",
        "Python Developer",
        "NoC2CBad",
        "Remote",
        "Contract",
        """
        Python, SQL, AWS, Docker, backend APIs.
        No C2C. No third-party candidates. W2 only. No sponsorship provided.
        """,
    ),
    make_job(
        "EC15",
        "AI Engineer",
        "W2SponsorOK",
        "Remote",
        "Contract",
        """
        Python, LLM, RAG, LangChain, AWS, FastAPI, Docker.
        W2 only. Visa sponsorship available.
        Work authorization: US citizenship/visa not required.
        """,
    ),

    # -----------------------------
    # Experience edge cases
    # -----------------------------
    make_job(
        "EC16",
        "Python Developer",
        "FiveToSevenBad",
        "Remote",
        "Full-time",
        """
        Python, SQL, AWS, Docker, REST APIs.
        Required experience: 5-7 years of backend software development.
        """,
    ),
    make_job(
        "EC17",
        "Data Engineer",
        "ThreeToSixBad",
        "Remote",
        "Full-time",
        """
        Python, Spark, Airflow, Databricks, SQL, AWS.
        Looking for 3 to 6 years of data engineering experience.
        """,
    ),
    make_job(
        "EC18",
        "Python Backend Engineer",
        "PreferredEightOK",
        "Remote",
        "Full-time",
        """
        Required: 3+ years Python, FastAPI, SQL, AWS, Docker.
        Preferred: 8+ years experience with distributed systems.
        """,
    ),
    make_job(
        "EC19",
        "Data Analyst",
        "CompanyHistoryOK",
        "Remote",
        "Full-time",
        """
        Our company has 10 years of experience serving analytics customers.
        Candidate requirements: 3+ years SQL, Tableau, Power BI, dashboards, reporting.
        """,
    ),
    make_job(
        "EC20",
        "Machine Learning Engineer",
        "DegreeEquivalentOK",
        "Remote",
        "Full-time",
        """
        Python, machine learning, PyTorch, pandas, NumPy, AWS.
        Bachelor's degree plus 2 years experience or Master's degree plus 0 years experience.
        """,
    ),

    # -----------------------------
    # Location edge cases
    # -----------------------------
    make_job(
        "EC21",
        "Python Developer",
        "SeattleOK",
        "Seattle, WA",
        "Full-time",
        """
        Python, SQL, AWS, Docker, REST APIs. 3+ years experience.
        """,
    ),
    make_job(
        "EC22",
        "Data Engineer",
        "WashingtonStateOK",
        "Washington State",
        "Full-time",
        """
        Python, Spark, Databricks, Airflow, SQL, AWS. 4 years experience.
        """,
    ),
    make_job(
        "EC23",
        "Python Developer",
        "DCBad",
        "Washington, DC",
        "Full-time",
        """
        Python, SQL, AWS, Docker, REST APIs.
        """,
    ),
    make_job(
        "EC24",
        "Data Engineer",
        "RemoteVABad",
        "Remote in VA only",
        "Full-time",
        """
        Python, Spark, Databricks, Airflow, SQL, AWS.
        """,
    ),
    make_job(
        "EC25",
        "Analytics Engineer",
        "ESTOK",
        "Remote - EST hours",
        "Full-time",
        """
        SQL, dbt, Power BI, Tableau, Looker, dashboards, reporting, analytics.
        """,
    ),

    # -----------------------------
    # Job type edge cases
    # -----------------------------
    make_job(
        "EC26",
        "Python Developer",
        "ContractToHireOK",
        "Remote",
        "Contract-to-hire",
        """
        Python, SQL, AWS, Docker, REST APIs. 3+ years experience.
        """,
    ),
    make_job(
        "EC27",
        "Machine Learning Intern",
        "InternBad",
        "Remote",
        "Internship",
        """
        Python, ML, PyTorch, SQL.
        """,
    ),
    make_job(
        "EC28",
        "Part-time Python Developer",
        "PartTimeBad",
        "Remote",
        "Part-time",
        """
        Python, SQL, AWS, Docker.
        """,
    ),
    make_job(
        "EC29",
        "Python Developer",
        "FullTimeContractOK",
        "Remote",
        "Full-time, Contract",
        """
        Python, SQL, AWS, Docker, REST APIs.
        """,
    ),
    make_job(
        "EC30",
        "Data Analyst",
        "MissingTypeOK",
        "Remote",
        "",
        """
        SQL, Power BI, Tableau, dashboards, reporting, analytics.
        """,
    ),
]


def case_id(record) -> str:
    return record.job_url.rstrip("/").split("/")[-1]


def run_filter():
    return app.filter_records(
        records=TEST_CASES,
        min_strong_keyword_hits=3,
        allowed_job_types=["fulltime", "contract"],
        strong_keywords=app.STRONG_KEYWORDS_DEFAULT,
        exclude_companies=app.EXCLUDE_COMPANIES_DEFAULT,
        exclude_job_keywords=app.EXCLUDE_JOB_KEYWORDS_DEFAULT,
        title_exclude_keywords=app.TITLE_EXCLUDE_KEYWORDS_DEFAULT,
        description_exclude_keywords=app.DESCRIPTION_EXCLUDE_KEYWORDS_DEFAULT,
        exclude_visa_keywords=app.EXCLUDE_VISA_KEYWORDS_DEFAULT,
        exclude_clearance_keywords=app.EXCLUDE_CLEARANCE_KEYWORDS_DEFAULT,
        allow_sponsorship_keywords=app.ALLOW_SPONSORSHIP_KEYWORDS_DEFAULT,
        excluded_location_keywords=app.EXCLUDED_LOCATION_KEYWORDS_DEFAULT,
        max_experience_years=5,
        exclude_unknown_experience=False,
    )


def main():
    print("Running edge cases against", APP_FILE)

    kept, rejected = run_filter()

    accepted_ids = {case_id(r) for r in kept}
    rejected_ids = {case_id(r) for r in rejected}

    accepted_df = app.records_to_df(kept)
    rejected_df = app.records_to_df(rejected)

    accepted_df.to_csv("edge_cases_accepted.csv", index=False)
    rejected_df.to_csv("edge_cases_rejected.csv", index=False)

    input_df = pd.DataFrame([
        {
            "case_id": case_id(r),
            "expected": EXPECTED[case_id(r)],
            "title": r.title,
            "company": r.company,
            "location": r.location,
            "job_type": r.job_type,
            "description": r.description,
        }
        for r in TEST_CASES
    ])
    input_df.to_csv("edge_cases_input.csv", index=False)

    summary_rows = []
    for tc in TEST_CASES:
        cid = case_id(tc)
        expected = EXPECTED[cid]
        actual = "ACCEPT" if cid in accepted_ids else "REJECT"

        reason = ""
        if actual == "ACCEPT":
            match = next((r for r in kept if case_id(r) == cid), None)
            if match:
                reason = (
                    f"match_path={getattr(match, 'match_path', '')}; "
                    f"core={getattr(match, 'core_match_reason', '')}; "
                    f"profile={getattr(match, 'best_resume_profile', '')}; "
                    f"profile_score={getattr(match, 'resume_profile_score', '')}; "
                    f"profile_reason={getattr(match, 'resume_profile_reason', '')}"
                )
        else:
            match = next((r for r in rejected if case_id(r) == cid), None)
            if match:
                reason = getattr(match, "rejection_reason", "")

        summary_rows.append({
            "case_id": cid,
            "expected": expected,
            "actual": actual,
            "pass": expected == actual,
            "title": tc.title,
            "location": tc.location,
            "job_type": tc.job_type,
            "reason": reason,
        })

    summary_df = pd.DataFrame(summary_rows)
    summary_df.to_csv("edge_cases_summary.csv", index=False)

    print("\nGenerated:")
    print("edge_cases_input.csv")
    print("edge_cases_accepted.csv")
    print("edge_cases_rejected.csv")
    print("edge_cases_summary.csv")

    print("\nSUMMARY:")
    print(summary_df.to_string(index=False))

    failed = summary_df[summary_df["pass"] == False]
    if not failed.empty:
        print("\nFAILED CASES:")
        print(failed.to_string(index=False))
        raise SystemExit(1)

    print("\nAll edge cases passed.")


if __name__ == "__main__":
    main()
