AI & Data Analytics Portfolio

A collection of end-to-end Machine Learning and Data Analytics projects focused on solving real-world business problems using predictive analytics, exploratory data analysis (EDA), feature engineering, and business intelligence.

This repository demonstrates the complete analytics lifecycle—from raw data preparation and visualization to predictive modeling and actionable business recommendations.

---

# Repository Structure

```
Country-Edu
│
├── Client Churn Risk & Revenue Forecasting for Managed IT Services
│
├── IT Support Cost Optimization
│
└── README.md
```

---

# Projects Included

| Project | Objective | Machine Learning | Business Domain |
|----------|-----------|-----------------|----------------|
| **Client Churn Risk & Revenue Forecasting** | Predict enterprise client churn and forecast future revenue | Random Forest, Logistic Regression, Decision Tree, Prophet | Managed IT Services |
| **IT Support Cost Optimization** | Reduce IT support costs and predict ticket escalations | Random Forest, Logistic Regression, Decision Tree | IT Operations |

---

# Project 1 — Client Churn Risk & Revenue Forecasting for Managed IT Services

## Business Problem

Managed IT service providers rely heavily on long-term enterprise contracts. Losing high-value clients directly impacts recurring revenue and long-term profitability.

This project predicts enterprise client churn, identifies the strongest drivers behind churn, forecasts future revenue, and provides actionable strategies to improve customer retention.

### Business Questions Addressed

- Which enterprise clients are likely to churn in the next three months?
- What factors contribute the most to customer churn?
- How will revenue evolve over the next twelve months?
- What business actions could reduce churn by at least 5%?

---

## Dataset Challenges

- Approximately **10 million transaction-level records** aggregated into client-level features
- Around **12% missing financial information**
- **Class imbalance** with only **18% churned clients**

---

## Complete Pipeline

### Data Cleaning

- Missing value imputation
- Duplicate removal
- Date parsing
- Data validation

### Feature Engineering

- Contract Remaining Days
- Revenue Per Ticket
- Payment Risk
- Support Intensity
- Customer Value Segmentation
- Customer Risk Score
- Remaining Contract Category

### Exploratory Data Analysis

Business-oriented visualizations including:

- Churn distribution
- Revenue by region
- Revenue by company size
- Contract type analysis
- Customer satisfaction analysis
- Payment delay analysis
- SLA violation analysis
- Correlation heatmaps

### Machine Learning

Models compared:

- Logistic Regression
- Decision Tree
- Random Forest (Final Model)

Evaluation Metrics:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC

Random Forest was selected as the final production model based on overall predictive performance.

---

## Revenue Forecasting

A Prophet forecasting model was trained to predict revenue for the next **12 months**, allowing business stakeholders to estimate future growth while considering customer retention trends.

---

## Key Business Insights

Major churn drivers identified:

- Customer Health Score
- Product Usage
- Customer Satisfaction
- Payment Delay
- SLA Violations

Business recommendations include:

- CRM-based churn risk monitoring
- Enterprise client retention programs
- Migration from monthly to annual contracts
- Automated payment reminder workflows
- SLA monitoring and proactive customer engagement

---

# Project 2 — IT Support Cost Optimization

## Business Problem

Large enterprise IT support teams process millions of support tickets annually. Rising operational costs, slow resolution times, and unnecessary ticket escalations reduce efficiency and customer satisfaction.

This project analyzes support operations and builds a predictive model capable of identifying tickets likely to escalate before escalation occurs.

### Business Goals

- Reduce support costs by 20%
- Improve customer satisfaction
- Reduce ticket escalations
- Optimize engineer allocation

---

## Solution Overview

The project consists of three major components.

### Synthetic Data Generation

A configurable dataset generator creates realistic enterprise IT support data including:

- Ticket categories
- Priority levels
- Resolution times
- Engineer costs
- SLA breaches
- Escalation behavior

### Data Analytics

Comprehensive EDA covering:

- Support cost distribution
- Resolution time analysis
- Ticket priority trends
- SLA compliance
- Escalation rates
- Engineer productivity

### Machine Learning

Models evaluated:

- Logistic Regression
- Decision Tree
- Random Forest (Final Model)

Target Variable:

- Escalated (Yes / No)

Evaluation:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC
- Feature Importance

---

## Key Business Insights

Highest escalation risk occurs for:

- Network Issues
- Security Issues
- Enterprise Clients
- High Priority Tickets
- Resolution Times greater than six hours

Estimated business improvements:

- 8% cost reduction through automation
- 7% reduction through proactive escalation prevention
- 5% savings through optimized engineer allocation

---

# Skills Demonstrated

## Data Analytics

- Data Cleaning
- Missing Value Treatment
- Feature Engineering
- Exploratory Data Analysis
- Statistical Analysis
- Business Intelligence
- KPI Analysis

## Machine Learning

- Classification
- Predictive Analytics
- Random Forest
- Decision Trees
- Logistic Regression
- Model Evaluation
- Feature Importance

## Forecasting

- Time Series Forecasting
- Revenue Prediction
- Prophet

## Python Libraries

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Prophet
- Joblib
- Jupyter Notebook

---

# Repository Highlights

- End-to-End Machine Learning Projects
- Business-Oriented Problem Solving
- Predictive Analytics
- Revenue Forecasting
- Cost Optimization
- Feature Engineering
- Executive-Level Business Insights
- Professional Data Visualizations
- Reproducible Jupyter Notebooks
- Well-Documented Project Structure
