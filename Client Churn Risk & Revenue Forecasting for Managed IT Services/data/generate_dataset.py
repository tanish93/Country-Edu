import pandas as pd
import numpy as np

np.random.seed(42)

NUM_RECORDS = 50000

# -----------------------------
# Categories
# -----------------------------

issue_categories = [
    "Password Reset",
    "Email",
    "Software",
    "Hardware",
    "Network",
    "Database",
    "Security"
]

issue_prob = [0.25,0.20,0.20,0.15,0.12,0.05,0.03]

priorities = ["Low","Medium","High"]
priority_prob = [0.45,0.35,0.20]

client_types = ["Small","Medium","Enterprise"]
client_prob = [0.30,0.40,0.30]

engineers = [f"ENG_{i:03}" for i in range(1,51)]

# -----------------------------
# Resolution Time Rules
# -----------------------------

resolution_ranges = {
    "Password Reset":(0.2,1),
    "Email":(0.5,2),
    "Software":(1,4),
    "Hardware":(2,8),
    "Network":(3,12),
    "Database":(4,10),
    "Security":(5,15)
}

records = []

for i in range(NUM_RECORDS):

    ticket_id = f"TKT{i+1:06}"

    created_date = pd.Timestamp("2025-01-01") + pd.to_timedelta(
        np.random.randint(0,365),
        unit="D"
    )

    issue = np.random.choice(issue_categories,p=issue_prob)

    priority = np.random.choice(priorities,p=priority_prob)

    client = np.random.choice(client_types,p=client_prob)

    engineer = np.random.choice(engineers)

    engineer_cost = np.random.randint(800,2501)

    low,high = resolution_ranges[issue]

    resolution = np.round(
        np.random.uniform(low,high),
        2
    )

    # High priority generally resolved faster
    if priority=="High":
        resolution*=0.85

    resolution=max(0.2,resolution)

    # SLA

    if priority=="High":
        sla_limit=4

    elif priority=="Medium":
        sla_limit=8

    else:
        sla_limit=24

    sla_breached="Yes" if resolution>sla_limit else "No"

    escalation_count=0

    escalation_probability=0.05

    if issue in ["Network","Security"]:
        escalation_probability+=0.25

    if client=="Enterprise":
        escalation_probability+=0.10

    if resolution>6:
        escalation_probability+=0.15

    if priority=="High":
        escalation_probability+=0.10

    escalated=np.random.rand()<escalation_probability

    if escalated:
        escalation_count=np.random.randint(1,4)

    total_cost=round(resolution*engineer_cost,2)

    # Customer Rating

    if resolution<2 and not escalated:
        rating=np.random.uniform(4.2,5)

    elif resolution<5:
        rating=np.random.uniform(3.2,4.4)

    else:
        rating=np.random.uniform(1.5,3.5)

    if sla_breached=="Yes":
        rating-=0.5

    rating=max(1,min(5,rating))

    closed_date=created_date+pd.to_timedelta(
        int(np.ceil(resolution)),
        unit="h"
    )

    status="Closed"

    records.append([
        ticket_id,
        created_date,
        closed_date,
        issue,
        priority,
        round(resolution,2),
        engineer_cost,
        client,
        engineer,
        escalation_count,
        sla_breached,
        round(rating,1),
        status,
        total_cost,
        "Yes" if escalated else "No"
    ])

columns=[
"Ticket_ID",
"Created_Date",
"Closed_Date",
"Issue_Category",
"Priority",
"Resolution_Time_Hours",
"Engineer_Cost_Per_Hour",
"Client_Type",
"Engineer_ID",
"Escalation_Count",
"SLA_Breached",
"Customer_Rating",
"Ticket_Status",
"Total_Cost",
"Escalated"
]

df=pd.DataFrame(records,columns=columns)

# -----------------------------
# Introduce Missing Data
# -----------------------------

for col in [
    "Resolution_Time_Hours",
    "Engineer_Cost_Per_Hour",
    "Customer_Rating"
]:
    idx=df.sample(frac=0.05,random_state=np.random.randint(1000)).index
    df.loc[idx,col]=np.nan

df.to_csv("support_tickets.csv",index=False)

print(df.head())

print("\nDataset Shape:",df.shape)

print("\nDataset Saved Successfully!")