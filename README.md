# Student Job Board Analytics

## Project Overview

An exploratory data analysis project based on student job application data from July to September 2026.

The objective was to analyse application sources, shortlisting patterns, and employer response times to identify useful trends and potential improvements in the application process.

The dataset contains 1,200 application records across different role categories, application sources, and work modes.

## Tools & Technologies

- **Python:** Pandas, NumPy, Matplotlib
- **SQL:** Data aggregation, conditional queries, and analytical calculations
- **Git & GitHub:** Version control and project management

## Data Preparation

The dataset was inspected and cleaned before analysis.

Key preparation steps included:

- Standardising categorical values and inconsistent text formats.
- Removing duplicate application records using `application_id`.
- Replacing missing application sources with `unknown`.
- Converting application dates into datetime format.
- Preserving missing reply-time values because they indicate applications without a recorded response.

## Analysis & Key Findings

### 1. Hiring Performance by Application Source

Hiring rates were calculated as hires per 100 applications.

| Source | Hires per 100 applications |
|---|---:|
| Referral | 10.74 |
| Email | 8.13 |
| Search | 5.69 |
| College | 3.37 |
| Social | 2.33 |
| Unknown | 0.00 |

Referral applications had the highest overall hiring rate. Source performance was also examined across individual role categories.
![Q1 Hiring Rate Heatmap](Q1_hiring_rate_heatmap.png)
### 2. Shortlisting vs Application Completion

| Application Progress | Shortlisting Rate |
|---|---:|
| Fewer than 4 steps | 9.28% |
| All 4 steps | 48.39% |

Applicants completing all four steps had a 39.10 percentage-point higher shortlisting rate.
![Q2 Shortlisting vs Application Completion](Q2_shortlisting_rate.png)
### 3. Paid vs Unpaid Application Responses

| Metric | Paid | Unpaid |
|---|---:|---:|
| Average reply time | 3.22 days | 7.62 days |
| No-reply rate | 13.08% | 29.61% |

Unpaid roles had longer average response times and a substantially higher no-reply rate.
![Q3 Paid vs Unpaid Application Responses](Q3_reply_analysis.png)
## Visualisations

Three visualisations were created using Matplotlib:

1. Hiring rate heatmap across application sources and role categories.
2. Shortlisting rate comparison by application completion.
3. Paid vs unpaid application response comparison.

## Recommendations

- Monitor referral-based sourcing while evaluating performance separately across role categories.
- Encourage applicants to complete all four application steps.
- Review employer follow-up practices, particularly for unpaid opportunities.

## Limitations

- Fifteen applications had an unknown application source.
- Missing reply-time values were treated as no recorded reply; they do not necessarily indicate permanent non-response.
- The analysis identifies associations and patterns, not causal relationships.
- Findings are based on a three-month dataset and may not represent longer-term trends.

## AI Assistance

AI tools were used for guidance, troubleshooting, and assistance with visualisation code. The analytical queries, data-cleaning decisions, and interpretation of results were reviewed and validated by the author.

## Conclusion

This project demonstrates a practical workflow for cleaning application data, analysing recruitment metrics using SQL and Python, and communicating findings through visualisations and actionable recommendations.