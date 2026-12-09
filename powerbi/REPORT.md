# Product Pulse | Executive product review
Status: report build specification, not a finished PBIX.
Audience: Head of Product, Growth and Analytics.
Canvas: 16:9, navy #14263D, teal #007F86, neutral #F4F6F8; red only for adverse variance.
## Model
Import generated users.csv as Users. Set signup_date to Date. Create Date dimension with CALENDAR(MIN(Users[signup_date]),MAX(Users[signup_date])) and a one-to-many relationship to Users[signup_date]. Mark as date table.
## Measures
```dax
Signups = COUNTROWS(Users)
Activated = SUM(Users[activated])
Activation Rate = DIVIDE([Activated],[Signups])
D7 Retained = SUM(Users[retained_d7])
D7 Retention = DIVIDE([D7 Retained],[Signups])
Activation Prior Month = CALCULATE([Activation Rate],DATEADD('Date'[Date],-1,MONTH))
Activation Change pp = 100 * ([Activation Rate]-[Activation Prior Month])
```
## Pages
1. Executive overview: KPI cards, monthly retention line, channel comparison, prior-month activation change. Date and channel slicers.
2. Activation funnel: signups, activated, retained D7; channel breakdown and user counts.
3. Cohort review: signup month by channel matrix with D7 retention and conditional formatting.
4. Experiment: variant activation rates and sample sizes; show p-value from analyze.py separately, no causal claims beyond simulated experiment.
5. Channel drill-through: filter by channel; show counts and cohort trend.
## QA
Reconcile totals with analyze.py. D7 denominator is all signups, not activated users. All synthetic cohorts are fully observed. No DAU/MAU or churn claims: event-level activity is not present.
## Decision log
Investigate channels with low activation and high volume; validate hypotheses with real instrumentation before proposing rollout. Synthetic differences reflect generator assumptions.
