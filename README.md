# Customer Segmentation & Churn Pattern Analytics in European Banking

## Project Overview

This project focuses on analysing customer segmentation and churn patterns in the European banking sector.

Customer churn occurs when customers stop using a bank's services. Understanding customer behaviour and identifying customer groups with higher churn rates can help banks develop better customer retention strategies.

The project uses Python-based data analysis and an interactive Streamlit dashboard to explore customer behaviour, geographical differences, and potential churn risk.

## Project Objectives

- Analyse overall customer churn patterns.
- Identify customer segments with higher churn rates.
- Compare churn rates across France, Germany, and Spain.
- Study the relationship between customer age, tenure, account balance, and activity.
- Identify high-risk customer segments using rule-based segmentation.
- Develop an interactive dashboard for exploring the findings.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Jupyter Notebook
- Visual Studio Code

## Dataset Description

The dataset contains 10,000 customer records and 14 original columns.

Key attributes include:

- Customer ID
- Credit Score
- Geography
- Gender
- Age
- Tenure
- Account Balance
- Number of Products
- Credit Card Ownership
- Active Membership
- Estimated Salary
- Customer Exit Status

The dataset covers customers from France, Germany, and Spain.

**Note:** The original dataset is not included in this public repository because it contains customer-identifying fields. Only share data that you are authorised to publish.

## Project Structure

```text
European_Banking_Churn_Analytics/
│
├── notebook/
│   └── 01_Data_Inspection.ipynb
│
├── dashboard/
│   └── app.py
│
├── reports/
│   └── European_Banking_Churn_Final_Project_Report.pdf
│
└── README.md
```

## Key Findings

- Total customers analysed: 10,000
- Customers churned: 2,037
- Overall churn rate: 20.37%
- Germany recorded the highest geographical churn rate at 32.44%.
- Customers aged 46–60 had the highest age-group churn rate at 51.12%.
- Inactive customers had a churn rate of 26.85%.
- High-balance customers had a churn rate of 25.23%.

## Risk Segmentation

Customers were divided into three categories using account balance and activity status:

| Risk Category | Churn Rate |
|---|---:|
| High Risk | 32.77% |
| Medium Risk | 19.63% |
| Low Risk | 10.93% |

These categories are based on predefined business rules and are not machine-learning predictions.

## Interactive Dashboard

The project includes a Streamlit dashboard with five sections:

1. Churn Overview
2. Geography & Demographics
3. Risk Analysis
4. Financial Exposure
5. Customer Explorer

The dashboard allows users to explore customer segments, apply filters, view KPIs, and understand churn patterns through charts and tables.

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/European_Banking_Churn_Analytics.git
```

Replace `YOUR-USERNAME` with your GitHub username.

### 2. Install the required libraries

```bash
pip install pandas numpy matplotlib seaborn streamlit
```

### 3. Add the dataset

Place the authorised dataset file inside a folder named `DATA` using this filename:

`European_Bank_Analyzed.csv`

### 4. Run the Streamlit dashboard

```bash
streamlit run dashboard/app.py
```

## Project Outcome

This project demonstrates how data analytics can help explore customer churn behaviour, identify important customer segments, and support data-driven customer retention strategies in the banking industry.

## Author

**Shifa Asif**

Project developed as part of the Unified Mentorship Programme.

---

*Thank you for visiting this project repository!*
