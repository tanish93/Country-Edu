# IT Support Cost Optimization — Data Analysis & Escalation Prediction

Analyzing IT support ticket data to cut support cost, protect customer
satisfaction, and reduce unnecessary escalations, using EDA plus a Random
Forest model that predicts which tickets will escalate.

## Problem Statement

Our company handles ~2 million IT support tickets per year. Each ticket
records issue category, priority, resolution time, cost per engineer hour,
client type (Small / Medium / Enterprise), and escalation count. Management
goals:

1. Reduce total support cost by **20%**
2. Improve customer satisfaction above **4.2**
3. Reduce unnecessary escalations
4. Optimize engineer allocation

**Operating constraints (target production environment)**
- Data streaming speed: 50,000 events/second
- Up to 20% of fields missing at random
- Predictions must return within 5 seconds

## Proposed Solution

The solution is built in three layers:

1. **Synthetic data layer** (`generate_dataset.py`) — since real ticket data
   isn't available for this exercise, a configurable generator produces a
   realistic ticket dataset with the same distributions and relationships
   you'd expect in production: issue-category mix, priority-dependent
   resolution times, SLA breach logic, and an escalation probability model
   that increases for Network/Security issues, Enterprise clients, slow
   resolutions, and High priority tickets.
2. **Analysis layer** (Jupyter notebook) — cleans the data, engineers
   time-based features, and builds a KPI dashboard (total cost, escalation
   rate, SLA compliance, resolution time by category/priority) to find where
   cost and escalations concentrate.
3. **Prediction layer** — a Random Forest classifier trained to predict
   `Escalated` from ticket attributes, so high-risk tickets can be flagged
   and routed proactively instead of escalating reactively. The trained model
   is persisted as `escalation_model.pkl` for reuse without retraining.

The KPI findings and model's feature importances are then translated into
the business recommendations below (automation targets, engineer
reallocation, escalation-risk triage).

**Honest framing**: this repo demonstrates the analysis and modeling
approach on a representative dataset. It does not yet include a streaming
ingestion pipeline or a latency-tested inference service — see Limitations.

## Architecture

```
                 ┌───────────────────────┐
                 │  generate_dataset.py   │
                 │  → support_tickets.csv │
                 └───────────┬────────────┘
                              │
                    ┌─────────▼─────────┐
                    │  Data Cleaning     │
                    │  - null handling   │
                    │  - dedup           │
                    └─────────┬─────────┘
                              │
                    ┌─────────▼─────────┐
                    │ Feature Engineering│
                    │  - date → month/   │
                    │    day/year        │
                    │  - label encoding  │
                    └─────────┬─────────┘
                              │
                ┌─────────────┼─────────────┐
                │                           │
      ┌─────────▼─────────┐       ┌─────────▼─────────┐
      │  EDA & KPI         │       │  ML Model Training │
      │  Dashboard         │       │  (LogReg / Tree /  │
      │  (Jupyter)         │       │   Random Forest)   │
      └─────────┬─────────┘       └─────────┬─────────┘
                │                           │
                │                 ┌─────────▼─────────┐
                │                 │ escalation_model   │
                │                 │       .pkl         │
                │                 └─────────┬─────────┘
                │                           │
      ┌─────────▼───────────────────────────▼─────────┐
      │         Business Recommendations                │
      │  cost savings, staffing, escalation reduction    │
      └───────────────────────────────────────────────┘
```

**Pipeline stages**

1. **Data generation** — `generate_dataset.py` produces `support_tickets.csv`
   with configurable volume (currently 50,000 rows) and ~5% missingness on
   three numeric columns.
2. **Cleaning** — median-impute missing numeric fields
   (`Resolution_Time_Hours`, `Engineer_Cost_Per_Hour`, `Customer_Rating`),
   drop duplicate tickets.
3. **Feature engineering** — derive `Month` / `Day` / `Year` from timestamps;
   label-encode categorical fields (`Issue_Category`, `Priority`,
   `Client_Type`, `Engineer_ID`, `SLA_Breached`, `Escalated`).
4. **EDA** — KPI dashboard (total cost, avg resolution time, escalation
   rate, SLA compliance) plus category/priority/client/engineer breakdowns.
5. **Modeling** — Logistic Regression, Decision Tree, and Random Forest
   classifiers trained to predict `Escalated`; Random Forest is the one
   saved to disk and carried forward.
6. **Evaluation** — accuracy, precision, recall, F1, confusion matrix,
   ROC-AUC, feature importance.
7. **Business layer** — translates model and EDA findings into estimated
   annual savings (automation, reduced escalation, engineer allocation).

## Repo Structure

```
.
├── notebooks/
│   └── IT_Support_Cost_Optimization_Presentation.ipynb
├── data/
│   └── support_tickets.csv          # generated by generate_dataset.py
├── models/
│   └── escalation_model.pkl
├── generate_dataset.py
├── requirements.txt
└── README.md
```

## Setup Instructions

```bash
# 1. Clone the repo
git clone https://github.com/<your-username>/it-support-cost-optimization.git
cd it-support-cost-optimization

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Generate the dataset
python generate_dataset.py
# creates support_tickets.csv in the project root — move it to data/
mv support_tickets.csv data/

# 5. Launch the notebook
jupyter notebook notebooks/IT_Support_Cost_Optimization_Presentation.ipynb
```

Note: the notebook currently reads the CSV from a hardcoded local Windows
path. Before publishing, change the load cell to a relative path:

```python
df = pd.read_csv("data/support_tickets.csv")
```

## Model

- **Target**: `Escalated` (Yes/No)
- **Algorithm**: Random Forest Classifier (`n_estimators=200`), compared
  against Logistic Regression and a Decision Tree baseline
- **Evaluation**: accuracy, precision, recall, F1, ROC-AUC, confusion matrix,
  feature importance
- **Artifact**: `models/escalation_model.pkl` (saved via `joblib`)

### Loading the model for inference

```python
import joblib
model = joblib.load("models/escalation_model.pkl")
prediction = model.predict(sample_df)
probability = model.predict_proba(sample_df)
```

## Key Findings & Business Recommendations

- Escalation risk is highest for Network/Security issues, Enterprise
  clients, High-priority tickets, and tickets with resolution time over 6
  hours — these are the highest-value targets for proactive triage.
- Cost and escalation rate vary significantly by issue category — prioritize
  automation for the highest-cost categories first.
- A subset of engineers/issue types account for a disproportionate share of
  total cost — targeted training or reallocation reduces average ticket
  cost.
- Modeled savings opportunity (from current cost baseline):
  - Automation: 8%
  - Reduced escalation: 7%
  - Engineer allocation optimization: 5%

## Limitations & Next Steps

This project is a proof of concept on a synthetic dataset, not a production
system. Known gaps, stated plainly rather than glossed over:

- **Volume**: the generator produces 50,000 tickets by default, not the 2M/year
  stated in the problem. `NUM_RECORDS` is a single constant and can be scaled
  up, but hasn't been tested at full production volume.
- **Missing data**: only ~5% of three numeric columns are nulled, not the
  20%-across-fields the problem statement specifies. The cleaning step
  (median imputation) hasn't been validated against the higher missingness
  rate or against missing categorical values.
- **Streaming (50,000 events/sec)**: not implemented. The current pipeline
  is batch/offline (`pandas` over a static CSV). A production version would
  need an ingestion layer (e.g. Kafka) feeding a stateless scoring service.
- **5-second prediction latency**: not benchmarked. Random Forest inference
  itself is fast, but no load test has been run to confirm the SLA under
  concurrent requests.
- Planned: a lightweight FastAPI/Flask inference endpoint wrapping
  `escalation_model.pkl`, a load test against the latency SLA, and a
  regenerated dataset at higher volume/missingness to match the stated
  constraints.

## Tech Stack

Python, pandas, NumPy, Matplotlib, Seaborn, scikit-learn, joblib, Jupyter

## License

MIT (or update to your preferred license)
