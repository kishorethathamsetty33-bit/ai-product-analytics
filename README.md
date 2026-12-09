# Product Analytics & User Retention
Portfolio prototype for a subscription product. Synthetic data only; no employer affiliation or production claims.

## Run
Python 3.11: `pip install -r requirements.txt`, `python generate.py`, `python analyze.py`, `streamlit run app.py`.
Import data/users.csv into Power BI Desktop and follow powerbi/REPORT.md. Native PBIX and live deployment are not included yet.

## Decision questions
Which acquisition channels activate and retain users? Does onboarding variant B improve activation? Where should the product team investigate friction?
See SQL queries, metric definitions and report specification. The AI feature is optional, uses aggregate metrics only and never executes generated SQL.
