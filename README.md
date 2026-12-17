# Digital-Payment-Fraud-Analytics
Online Fraud Payment Detection using different Channels
# Digital Payment & Fraud Analytics Dashboard

An end-to-end data analytics project focused on exploring digital
payment transactions, payment performance, and simulated fraud patterns
using **Power BI**, **Python**, **SQL**, and **CSV datasets**.

> **Note:** The dataset is synthetic and intended for learning and
> portfolio demonstration. Fraud flags and risk scores are simulated;
> they do not represent real banking or customer records.

## Dashboard Preview

Add your Power BI screenshots to the `images/` folder and update the
image paths below.

### Page 1 --- Executive Overview

![Executive Overview](Digital_Payment_Fraud_Analytics/power_bi/images/page1_executive_overview.png)

### Page 2 --- Fraud Deep Dive

![Fraud Deep Dive](Digital_Payment_Fraud_Analytics/power_bi/images/page2_fraud_deep_dive.png)

### Page 3 --- Customer & Merchant Risk

![Customer & Merchant Risk](Digital_Payment_Fraud_Analytics/power_bi/images/page3_customer_&_merchant_risk.png)

### Page 4 --- Payment Operations

![Payment Operations](Digital_Payment_Fraud_Analytics/power_bi/images/page4_payment_operations.png)

## Project Objectives

-   Monitor overall transaction volume and payment value.
-   Understand fraud transaction counts, fraud rate, and risk
    distribution.
-   Explore fraud patterns by payment method, channel, merchant
    category, and risk tier.
-   Analyze customer, merchant, and KYC-related patterns.
-   Review payment approvals, declines, and device usage.
-   Build an interactive multi-page Power BI report with slicers and
    KPIs.

## Tools & Technologies

-   **Power BI Desktop** --- data modeling, DAX measures, interactive
    report pages, and visualization.
-   **Python** --- data preparation and exploratory analysis (where
    applicable).
-   **SQL** --- analytical queries (where applicable).
-   **CSV** --- source datasets.

## Dataset

The project uses the following datasets:

  -----------------------------------------------------------------------
  File                                Description
  ----------------------------------- -----------------------------------
  `transactions.csv`                  Transaction-level data, including
                                      amount, timestamp, status, payment
                                      method, channel, device, and
                                      simulated fraud/risk fields.

  `customers.csv`                     Customer attributes such as
                                      customer ID, city, and KYC status.

  `merchants.csv`                     Merchant attributes and merchant
                                      risk information.
  -----------------------------------------------------------------------

Update the filenames and descriptions if your repository uses different
names.

## Data Model

The core Power BI model uses these relationships:

-   `customers[customer_id]` **1 → many** `transactions[customer_id]`
-   `merchants[merchant_id]` **1 → many** `transactions[merchant_id]`

Use single-direction filtering from the dimension tables (`customers`,
`merchants`) to the fact table (`transactions`). Any pre-aggregated
report/output tables should remain disconnected unless there is a clear
modeling requirement.

## Dashboard Pages

### 1. Executive Overview

-   Total transactions
-   Total payment value
-   Fraud transactions
-   Fraud rate
-   Monthly payment value and fraud trends
-   Payment method mix

### 2. Fraud Deep Dive

-   Fraud by payment method
-   Fraud by transaction channel
-   Fraud by merchant category
-   Fraud by risk tier
-   Slicers for payment method, channel, and risk tier

### 3. Customer & Merchant Risk

-   Customer and merchant KPIs
-   Fraud by customer city
-   Transaction distribution by KYC status
-   Fraud by merchant risk tier
-   Customer/transaction risk analysis
-   Slicers for city, KYC status, and merchant risk tier

### 4. Payment Operations

-   Total transactions
-   Approved transactions
-   Approval rate
-   Declined transactions
-   Transaction status analysis
-   Device distribution
-   Hourly transaction activity (if the timestamp field supports
    hour-level analysis)
-   Slicers for payment method, device type, and transaction channel

## Key DAX Measures

The report includes measures such as:

-   `Total Transactions`
-   `Total Payment Value`
-   `Fraud Transactions`
-   `Fraud Rate %`
-   `Fraud Value`
-   `Average Transaction Value`
-   `Approved Transactions`
-   `Approval Rate %`
-   `Declined Transactions`
-   `High Risk Transactions`

Risk-tier thresholds are project-defined analytical assumptions. They
should not be interpreted as official fraud-detection standards.

## Repository Structure

A suggested GitHub structure:

``` text
digital-payment-fraud-analytics/
│
├── README.md
├── data/
│   ├── transactions.csv
│   ├── customers.csv
│   └── merchants.csv
│
├── powerbi/
│   └── Digital_Payment_Fraud_Analytics.pbix
│
├── images/
│   ├── page-1-executive-overview.png
│   ├── page-2-fraud-deep-dive.png
│   ├── page-3-customer-merchant-risk.png
│   └── page-4-payment-operations.png
│
├── python/
│   └── analysis.ipynb
│
└── sql/
    └── analysis_queries.sql
```

Only include folders/files that actually exist in your project. If you
have not created a `.pbix`, do not add a placeholder file---save the
Power BI report from Power BI Desktop first.

## How to View the Project

1.  Open the screenshots in the `images/` folder to review the dashboard
    pages.
2.  To interact with the report, download the `.pbix` file from
    `powerbi/`.
3.  Open it using Power BI Desktop.
4.  If Power BI asks for a data source location, update the source paths
    to the CSV files in `data/`, then refresh the report.

## Add Screenshots to GitHub

1.  In your project folder, create a folder named `images`.
2.  Export or capture each completed Power BI report page.
3.  Save the screenshots using the filenames shown in the Dashboard
    Preview section.
4.  Put the images inside `images/`.
5.  Commit and push the `README.md` and `images/` folder to GitHub.

For clear screenshots, hide unnecessary panes, use Fit to page, and
capture the full report canvas at a readable resolution.

## Push the Project to GitHub

### Option A --- If you already created an empty GitHub repository

Open PowerShell or Terminal in your project folder and run:

``` bash
git init
git add .
git commit -m "Initial commit: Digital Payment and Fraud Analytics"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace the remote URL with your own GitHub repository URL.

### Option B --- If Git is already connected to the repository

After adding or changing files, run:

``` bash
git status
git add README.md images/
git commit -m "Add dashboard screenshots and project README"
git push
```

If you also changed the PBIX, data, notebook, or SQL files, add those
files/folders too.

### Verify the upload

1.  Open your GitHub repository in the browser.
2.  Confirm that `README.md` appears on the repository home page.
3.  Open the README and check that all four screenshots render.
4.  Open the `powerbi/` folder and confirm the `.pbix` file is present
    if you intend to share the interactive report.

## Important: Protect Your Data

-   Do not upload real customer names, phone numbers, account numbers,
    credentials, API keys, or confidential banking data.
-   Upload only synthetic, anonymized, or otherwise authorized data.
-   Check the repository contents before pushing. A public GitHub
    repository is visible to everyone.
-   Power BI files can contain imported data. Confirm that the PBIX
    contains no sensitive information before sharing it.

## Author

**Your Name**

-   GitHub: [YOUR-GITHUB-PROFILE](https://github.com/YOUR-USERNAME)
-   Project: Digital Payment & Fraud Analytics

------------------------------------------------------------------------

If you found this project useful, feel free to star the repository.
