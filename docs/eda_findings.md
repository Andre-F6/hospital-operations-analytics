# Exploratory Data Analysis Findings

## Dataset Overview

- Source: UCI Diabetes 130-US Hospitals dataset
- Collection period: 1999–2008
- Total encounters: 101,766
- Unique patients: 71,518
- Original columns: 50
- Duplicate records: 0
- Duplicate encounter IDs: 0

## Preliminary Healthcare Metrics

| Metric | Value |
|---|---:|
| Average length of stay | 4.40 days |
| Median length of stay | 4 days |
| Average medications per encounter | 16.02 |
| Average lab procedures per encounter | 43.10 |
| Recorded readmission under 30 days | 11.16% |
| Adjusted readmission percentage | 11.39% |

## Missing Data

| Column | Missing records | Percentage |
|---|---:|---:|
| weight | 98,569 | 96.86% |
| medical_specialty | 49,949 | 49.08% |
| payer_code | 40,256 | 39.56% |
| race | 2,273 | 2.23% |
| diag_3 | 1,423 | 1.40% |
| diag_2 | 358 | 0.35% |
| diag_1 | 21 | 0.02% |

## Encoded Missing Values

Several categorical identifiers represent unavailable, unknown, or unmapped information despite containing non-null integer values.

For example, admission type IDs 5, 6, and 8 account for 10,396 encounters with unavailable or unmapped admission types.

## Patient Attribute Consistency

- 1,574 patients have multiple recorded age groups.
- 123 patients have multiple recorded race values.
- 3 patients have multiple recorded gender values.

Demographic attributes should initially be preserved at the encounter level to avoid losing historical information.

## Preliminary Transformation Decisions

- Exclude weight from initial analytics due to extensive missing data.
- Preserve the original raw dataset.
- Retain encounters containing missing demographic information.
- Store diagnosis and payer codes as strings.
- Use encounter ID as the primary encounter identifier.
- Use patient ID to establish patient-to-encounter relationships.
- Create reference tables for categorical identifiers.
- Preserve meaningful distinctions between missing, unknown, and unmapped values.

## Readmission Methodology

The unadjusted percentage uses all encounters as the denominator.

The exploratory adjusted percentage excludes discharge disposition IDs 11, 13, 14, 19, 20, and 21, representing death or hospice-related outcomes.

This excludes 2,423 encounters, leaving 99,343 encounters and 11,314 recorded readmissions under 30 days.

## Limitations

- The dataset is historical and does not represent current hospital performance.
- The population consists of selected diabetes-related inpatient encounters.
- Recorded length of stay is restricted to 1–14 days.
- Readmission percentages are exploratory and are not standardized clinical quality measures.
- Observed statistical associations do not establish causation.
- The dataset does not contain Northwestern Medicine operational data.