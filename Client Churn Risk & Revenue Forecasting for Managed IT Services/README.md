# Client Churn Risk & Revenue Forecasting — Managed IT Services

Predicting which enterprise clients are likely to churn in the next 3 months, identifying the strongest churn drivers, and forecasting revenue 12 months out for a managed IT services provider (infrastructure management, cloud migration, security services, 24/7 support).

## Business Problem

The company manages 200 enterprise clients across infrastructure, cloud, security, and support engagements. Leadership needed answers to four questions:

- Which clients are likely to churn in the next 3 months?
- What factors are actually driving that churn?
- What will revenue look like over the next 12 months?
- What can be done to cut churn by 5%?

**Data constraints tackled in this project:**
- ~10M transaction-level support/billing records rolled up to client-level features
- 12% missing financial data (invoice amount, outstanding balance, payment delay)
- Class imbalance — only ~18% of clients are labeled churned

## Project Architecture

```
├── data/
│   ├── enterprise_clients.csv          # client-level analytics dataset (churn, revenue, health, usage, etc.)
│   ├── support_tickets.csv             # ticket-level operational data (issue category, SLA, resolution time)
│   └── generate_dataset.py             # synthetic support-ticket generator (50k records)
├── notebooks/
│   └── Client_Churn_Analysis.ipynb     # full pipeline: cleaning → EDA → modeling → forecasting
├── models/
│   └── churn_prediction_model.pkl      # trained Random Forest classifier (not committed — see below)
├── outputs/
│   ├── 12_month_revenue_forecast.csv   # Prophet forecast output (point + confidence interval)
│   └── figures/                        # exported charts (churn distribution, feature importance, ROC, forecast)
├── requirements.txt
├── .gitignore
└── README.md
```

## Pipeline Overview

The notebook runs as a single linear pipeline:

**1. Data Cleaning**
- Load `enterprise_clients.csv`, inspect shape/dtypes, quantify missingness per column
- Impute missing financial fields (`Invoice_Amount`, `Outstanding_Balance`, `Payment_Delay_Days`) with median values
- Drop duplicate records, parse contract date fields to `datetime`

**2. Feature Engineering**
- `Contract_Remaining_Days` — days left on contract relative to today
- `Revenue_Per_Ticket` — monthly revenue normalized by support load
- `Payment_Risk` — binary flag when payment delay exceeds 30 days
- `Support_Intensity` — weighted combination of support and critical tickets
- `Customer_Value` — Low / Medium / High tier based on monthly revenue
- `Customer_Risk_Score` — composite score from health score, SLA violations, payment delay, and product usage
- `Remaining_Contract` — bucketed contract runway (<3mo, 3–6mo, 6–12mo, >1yr)

**3. Exploratory Data Analysis**
Each chart in the notebook is paired with a business question, an observation, and a recommendation — covering churn distribution, revenue by company size/region, churn rate by contract type, satisfaction vs. churn, payment delay vs. churn, tenure, SLA violations, and a full correlation matrix.

**4. Churn Prediction Model**
- Categorical features label-encoded, target (`Churn`) separated from predictors
- 80/20 stratified train/test split
- Three classifiers trained and compared: **Logistic Regression**, **Decision Tree**, **Random Forest** (300 estimators)
- Evaluated on Accuracy, Precision, Recall, F1, and ROC-AUC
- **Random Forest selected as the final model** — best overall performance across metrics
- Feature importance extracted to identify top churn drivers
- Final model serialized with `joblib`

**5. Revenue Forecasting**
- Monthly revenue aggregated from `Contract_Start_Date`
- **Facebook Prophet** model fit with yearly seasonality enabled
- 12-month forward forecast generated with upper/lower confidence bounds
- Forecast table exported to `outputs/12_month_revenue_forecast.csv`

**6. Business Recommendations**
- Revenue-at-risk and revenue-saved estimates calculated for a 5% churn reduction target
- Findings translated into retention actions (below)


### Top Churn Drivers (Random Forest feature importance)

1. Customer Health Score
2. Product Usage
3. Customer Satisfaction
4. Payment Delay Days
5. SLA Violations

### Revenue Forecast

12-month Prophet forecast (see `outputs/12_month_revenue_forecast.csv`) shows revenue holding roughly stable with gradual growth and no major seasonal decline — conditional on maintaining current retention levels, since high-value enterprise accounts drive a disproportionate share of forecasted revenue.

## Recommendations to Reduce Churn by 5%

- **Deploy the risk score in the CRM** so account managers see churn probability per client, not just after the fact
- **Prioritize retention spend on Enterprise-tier accounts**, which contribute the most revenue and show elevated risk sensitivity
- **Push monthly-contract clients toward annual terms** — contract type is one of the clearest churn splits in the EDA
- **Automate payment-delay escalation** — payment behavior is a leading indicator, not just a symptom
- **Tie SLA performance directly to account health monitoring**, since SLA violations and low product usage compound churn risk

## Setup Instructions

### 1. Clone and create environment

```bash
cd client-churn-revenue-forecasting
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Add the data

Place `enterprise_clients.csv` in `data/`. If you don't have the original client-level dataset, regenerate a synthetic support-ticket dataset for the operational side with:

```bash
python data/generate_dataset.py
```

### 3. Run the pipeline

```bash
jupyter notebook notebooks/Client_Churn_Analysis.ipynb
```

Run all cells top to bottom. This will:
- Clean and feature-engineer the client dataset
- Train and compare the three classifiers
- Save the final Random Forest model to `models/churn_prediction_model.pkl`
- Fit the Prophet forecasting model and export `outputs/12_month_revenue_forecast.csv`

### 4. (Optional) Load the trained model without retraining

```python
import joblib
model = joblib.load("models/churn_prediction_model.pkl")
predictions = model.predict(X_new)
```

## Known Limitations & Future Work

- Class imbalance (18% churn) is currently handled only via stratified splitting — no oversampling (SMOTE) or class-weighting was applied. Adding this is likely to improve recall on the churn class specifically.
- No hyperparameter tuning was performed on the Random Forest; a grid/random search plus XGBoost comparison is a natural next step.
- Add SHAP for per-client explainability instead of relying solely on global feature importance.
- Wrap the trained model in a small Streamlit app or API endpoint for live scoring.
- Build a Power BI / Tableau executive dashboard on top of the risk scores and forecast output.

## License

MIT — see `LICENSE`.
