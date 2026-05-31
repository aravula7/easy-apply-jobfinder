"""
test_filter_cases_v2.py

Run from the same folder as streamlit_easy_apply_app_v13.py:

    python3 test_filter_cases_v2.py

Generated files:
    test_cases_input.csv
    test_cases_accepted.csv
    test_cases_rejected.csv
    test_cases_summary.csv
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
            f"Cannot find {app_file}. Put test_filter_cases.py in the same folder as {app_file}."
        )

    spec = importlib.util.spec_from_file_location("job_app", app_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load module spec for {app_file}")

    app = importlib.util.module_from_spec(spec)

    # Required for @dataclass on Python 3.14+
    sys.modules["job_app"] = app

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


def make_job(
    case_id: str,
    title,
    company,
    location,
    job_type,
    description,
):
    return app.JobRecord(
        source="test",
        search_term="test-case",
        title=safe_text(title),
        company=safe_text(company),
        location=safe_text(location),
        date_posted="2026-05-30",
        job_url=f"https://example.com/jobs/{case_id}",
        description=safe_text(description).strip(),
        job_type=safe_text(job_type),
        compensation="",
        is_remote="",
    )


EXPECTED = {
    "TC01": "ACCEPT",
    "TC02": "REJECT",
    "TC03": "ACCEPT",
    "TC04": "ACCEPT",
    "TC05": "REJECT",
    "TC06": "REJECT",
    "TC07": "ACCEPT",
    "TC08": "REJECT",
    "TC09": "ACCEPT",
    "TC10": "ACCEPT",
    "TC11": "REJECT",
    "TC12": "REJECT",
    "TC13": "ACCEPT",
    "TC14": "REJECT",
    "TC15": "ACCEPT",
    "TC16": "ACCEPT",
    "TC17": "REJECT",
    "TC18": "ACCEPT",
    "TC19": "ACCEPT",
    "TC20": "REJECT",
    "TC21": "ACCEPT",
    "TC22": "REJECT",
    "TC23": "ACCEPT",
    "TC24": "REJECT",
}


TEST_CASES = [
    make_job(
        "TC01",
        "Python Developer",
        "GoodTech",
        "Remote",
        "Full-time",
        """
        Required Qualifications:
        3+ years of experience with Python, REST APIs, SQL, AWS, Docker, FastAPI.
        Visa sponsorship: available.
        Work authorization: US citizenship/visa not required.
        """,
    ),
    make_job(
        "TC02",
        "Business Systems Developer",
        "WeakPythonInc",
        "Remote",
        "Full-time",
        """
        Required Qualifications:
        SQL, Excel, business systems, reporting.

        Not Required:
        Python, R, or data science tooling.
        """,
    ),
    make_job(
        "TC03",
        "Software Engineer, Agentic AI",
        "AgenticLabs",
        "Remote",
        "Full-time",
        """
        Build agentic AI applications using TypeScript, React, Node.js, REST APIs,
        Claude, Cursor, MCP, LLM workflows, prompt evaluation, and full-stack systems.
        This role does not mention Python, but strongly matches GenAI backend profile.
        1-4 years of experience.
        Visa sponsorship available.
        """,
    ),
    make_job(
        "TC04",
        "Senior Database Engineer",
        "DataPlatformCo",
        "Remote",
        "Full-time",
        """
        Build cloud data platforms using SQL Server, Databricks, database architecture,
        data pipelines, data warehouse concepts, analytics, reporting, cloud, and ETL.
        Strong database and data platform role with 5 years experience.
        """,
    ),
    make_job(
        "TC05",
        "Machine Learning Engineer",
        "NoVisaCo",
        "Remote",
        "Full-time",
        """
        Required: Python, ML, AWS, FastAPI.
        Work Authorization: Only US Citizens or Green Card holders. No visa holders or sponsorship.
        """,
    ),
    make_job(
        "TC06",
        "Machine Learning Engineer",
        "OptRejectCo",
        "Remote",
        "Full-time",
        """
        Required: Python, ML, SQL, AWS.
        OPT not accepted. CPT not accepted. No STEM OPT.
        """,
    ),
    make_job(
        "TC07",
        "AI Engineer",
        "SponsorCo",
        "Remote",
        "Contract",
        """
        Python, LangChain, LLM, RAG, AWS, FastAPI, Docker.
        Visa sponsorship: available.
        Work authorization: US citizenship/visa not required.
        """,
    ),
    make_job(
        "TC08",
        "Data Engineer",
        "ClearanceCo",
        "Remote",
        "Full-time",
        """
        Python, Spark, Kafka, Databricks, Airflow, AWS.
        Active security clearance required. Must be US Citizen.
        """,
    ),
    make_job(
        "TC09",
        "Machine Learning Engineer - Reinforcement Learning",
        "PonyAI",
        "Fremont, CA",
        "Full-time",
        """
        Founded in Silicon Valley.
        Preferred Skills: Python, reinforcement learning, PyTorch, TensorFlow,
        machine learning, model training, data pipelines, AWS.
        """,
    ),
    make_job(
        "TC10",
        "Python Software Developer",
        "SunnyvaleSoft",
        "Sunnyvale, CA",
        "Contract",
        """
        Python, SQL, REST APIs, Docker, AWS, backend development.
        4+ years experience.
        """,
    ),
    make_job(
        "TC11",
        "Python Software Developer",
        "VirginiaSoft",
        "Arlington, VA",
        "Contract",
        """
        Python, SQL, REST APIs, AWS, Docker.
        """,
    ),
    make_job(
        "TC12",
        "Lead Data Engineer",
        "LeadCo",
        "Remote",
        "Full-time",
        """
        Python, Spark, Kafka, Databricks, Airflow, AWS, data pipelines.
        """,
    ),
    make_job(
        "TC13",
        "Data Engineer",
        "NormalLeadTextCo",
        "Remote",
        "Full-time",
        """
        Python, Spark, Kafka, Databricks, Airflow, AWS.
        You may lead small initiatives, but the title is not Lead.
        """,
    ),
    make_job(
        "TC14",
        "Python Developer",
        "TooSeniorCo",
        "Remote",
        "Full-time",
        """
        Python, SQL, AWS, FastAPI, Docker.
        Requires 8+ years of professional software engineering experience.
        """,
    ),
    make_job(
        "TC15",
        "Analytics Engineer",
        "AnalyticsCo",
        "Remote",
        "Full-time",
        """
        SQL, dbt, Power BI, Tableau, Looker, DAX, dashboards, reporting,
        semantic layer, data warehouse, analytics engineering.
        3+ years experience.
        """,
    ),
    make_job(
        "TC16",
        "Data Scientist",
        "HealthAI",
        "Remote",
        "Full-time",
        """
        Python, machine learning, NLP, healthcare claims, HIPAA, FHIR, CPT, ICD-10,
        model training, PyTorch, pandas, NumPy.
        4+ years experience.
        """,
    ),
    make_job(
        "TC17",
        "Data Scientist",
        "PhDOnlyCo",
        "Remote",
        "Full-time",
        """
        Python, ML, NLP, AWS.
        PhD required. 6+ years of research experience required.
        """,
    ),
    make_job(
        "TC18",
        "Data Analyst",
        "BICompany",
        "Remote",
        "",
        """
        Power BI, Tableau, SQL, dashboards, reporting, business intelligence,
        analytics, data analysis.
        Job type is missing / NaN-style, should still be accepted.
        """,
    ),
    make_job(
        "TC19",
        "Software Engineer",
        "FullStackAI",
        "Remote",
        "Full-time",
        """
        Full-stack engineering with React, TypeScript, Node.js, REST APIs, AWS,
        Docker, Kubernetes, microservices, LLM integrations, AI agents, and Claude.
        2+ years experience.
        """,
    ),
    make_job(
        "TC20",
        "Platform Engineer",
        "PlatformBadTitle",
        "Remote",
        "Full-time",
        """
        Python, AWS, Docker, Kubernetes, Terraform, SQL.
        This should reject because platform is a title exclusion.
        """,
    ),
    make_job(
        "TC21",
        "Data Engineer",
        "PlatformGoodDescription",
        "Remote",
        "Full-time",
        """
        Python, Spark, Airflow, Databricks, AWS, data pipelines.
        This person will work on the data platform, but platform is not in the title.
        4 years experience.
        """,
    ),
    make_job(
        "TC22",
        "Security Engineer",
        "SecurityBadTitle",
        "Remote",
        "Full-time",
        """
        Python, AWS, Docker, APIs.
        This should reject because Security Engineer is a title exclusion.
        """,
    ),
    make_job(
        "TC23",
        "Python Backend Engineer",
        "SecurityGoodDescription",
        "Remote",
        "Full-time",
        """
        Python, FastAPI, REST APIs, AWS, Docker, SQL.
        Build secure APIs and security-aware backend systems.
        Title is not Security Engineer, so this should not be rejected by title.
        """,
    ),
    make_job(
        "TC24",
        "Data Engineer",
        "NoSponsorshipCo",
        "Remote",
        "Full-time",
        """
        Python, Spark, Kafka, Databricks, Airflow, AWS.
        We do not sponsor work visas now or in the future.
        """,
    ),
]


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


def case_id(record) -> str:
    return record.job_url.rstrip("/").split("/")[-1]


def main():
    print("Running test_filter_cases_v2.py against", APP_FILE)

    kept, rejected = run_filter()

    accepted_ids = {case_id(r) for r in kept}
    rejected_ids = {case_id(r) for r in rejected}

    accepted_df = app.records_to_df(kept)
    rejected_df = app.records_to_df(rejected)

    accepted_df.to_csv("test_cases_accepted.csv", index=False)
    rejected_df.to_csv("test_cases_rejected.csv", index=False)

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
    input_df.to_csv("test_cases_input.csv", index=False)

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
            "reason": reason,
        })

    summary_df = pd.DataFrame(summary_rows)
    summary_df.to_csv("test_cases_summary.csv", index=False)

    print("\nGenerated:")
    print("test_cases_input.csv")
    print("test_cases_accepted.csv")
    print("test_cases_rejected.csv")
    print("test_cases_summary.csv")

    print("\nSUMMARY:")
    print(summary_df.to_string(index=False))

    failed = summary_df[summary_df["pass"] == False]
    if not failed.empty:
        print("\nFAILED CASES:")
        print(failed.to_string(index=False))
        raise SystemExit(1)

    print("\nAll test cases passed.")


if __name__ == "__main__":
    main()
