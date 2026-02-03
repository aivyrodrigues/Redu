import pandas as pd
import numpy as np
import random

# Set a seed for consistent data
random.seed(42)
np.random.seed(42)

# --- CONFIGURATION ---
num_records = 100
neighborhoods = ['Dubai Marina', 'Downtown Dubai', 'JVC', 'Business Bay', 'Palm Jumeirah']

# --- GENERATE DATA ---
data = {
    'Tenant_ID': [f'T-{1000+i}' for i in range(num_records)],
    'Name': [f'Tenant_{i}' for i in range(num_records)],
    'Neighborhood': [random.choice(neighborhoods) for _ in range(num_records)],
    'Rent_Amount_AED': [],
    'Monthly_Income_AED': [],
    'Debt_Load_AED': [],
    'Credit_History_Years': [],
    'Bounced_Cheques': [],
    'Themis_AI_Damage_Score': [] 
}

for _ in range(num_records):
    hood = data['Neighborhood'][-1]
    base_rent = 60000 if hood in ['JVC'] else 90000
    rent = int(np.random.normal(base_rent, 15000))
    data['Rent_Amount_AED'].append(rent)

    # Income logic
    income = int(rent / 12 * random.uniform(1.5, 5.0))
    data['Monthly_Income_AED'].append(income)

    # Debt logic
    debt = int(income * random.uniform(0.1, 0.6))
    data['Debt_Load_AED'].append(debt)

    data['Credit_History_Years'].append(random.randint(1, 15))
    data['Bounced_Cheques'].append(1 if random.random() < 0.1 else 0)
    data['Themis_AI_Damage_Score'].append(int(np.random.exponential(10)))

df = pd.DataFrame(data)

# --- FINANCE TEAM LOGIC ---
df['Disposable_Income'] = df['Monthly_Income_AED'] - df['Debt_Load_AED']
df['Rent_Coverage_Ratio'] = df['Disposable_Income'] / (df['Rent_Amount_AED'] / 12)

def calculate_risk(row):
    if row['Bounced_Cheques'] > 0:
        return 'High Risk (Blacklist)'
    elif row['Rent_Coverage_Ratio'] < 1.2:
        return 'High Risk (Insolvent)'
    elif row['Rent_Coverage_Ratio'] < 2.0:
        return 'Medium Risk'
    else:
        return 'Low Risk (Verified)'

df['REDU_Risk_Status'] = df.apply(calculate_risk, axis=1)

df.to_csv('redu_rental_data.csv', index=False)
print("✅ Data Generated: redu_rental_data.csv")