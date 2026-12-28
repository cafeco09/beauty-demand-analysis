#!/usr/bin/env python3
"""Generate the full causal_driven_dataset.csv for all 8 countries.

Sample is standardized as urban women aged 18-40.
"""

import pandas as pd
import numpy as np

# Base demand intensity (2020) and growth parameters
countries = {
    'USA': {'base': 420, 'cagr': 0.027, 'income': 1.6, 'ecom_start': 22, 'premium_start': 38},
    'UK': {'base': 310, 'cagr': 0.026, 'income': 1.4, 'ecom_start': 18, 'premium_start': 35},
    'South Korea': {'base': 350, 'cagr': 0.032, 'income': 2.2, 'ecom_start': 35, 'premium_start': 45},
    'Japan': {'base': 290, 'cagr': 0.012, 'income': 0.8, 'ecom_start': 20, 'premium_start': 42},
    'China': {'base': 90, 'cagr': 0.065, 'income': 4.5, 'ecom_start': 25, 'premium_start': 18},
    'India': {'base': 30, 'cagr': 0.085, 'income': 5.8, 'ecom_start': 8, 'premium_start': 8},
    'Indonesia': {'base': 35, 'cagr': 0.078, 'income': 5.2, 'ecom_start': 10, 'premium_start': 10},
    'Vietnam': {'base': 40, 'cagr': 0.095, 'income': 5.5, 'ecom_start': 12, 'premium_start': 10},
}

years = list(range(2020, 2041))
rows = []

# Sample demographics: urban women 18-40
SEX = 'Female'
AGE_MIN = 18
AGE_MAX = 40

for country, params in countries.items():
    prev = params['base']
    for i, year in enumerate(years):
        if i == 0:
            demand = params['base']
            yoy_change = 0
            yoy_pct = 0
            cumul = 0
        else:
            noise = np.random.uniform(-0.003, 0.003)
            growth = params['cagr'] + noise
            demand = prev * (1 + growth)
            yoy_change = demand - prev
            yoy_pct = (yoy_change / prev) * 100
            cumul = ((demand / params['base']) - 1) * 100
        
        income = params['income'] + np.random.uniform(-0.3, 0.3)
        ecom = params['ecom_start'] + (i * 1.3)
        premium = params['premium_start'] + (i * 0.6)
        urban = 83 if country in ['USA', 'UK', 'Japan', 'South Korea'] else 50 + (i * 0.5)
        
        rows.append({
            'Year': year,
            'Country': country,
            'Demand_Intensity': round(demand, 1),
            'YoY_Change': round(yoy_change, 1),
            'YoY_Pct': round(yoy_pct, 2),
            'Cumul_Pct': round(cumul, 1),
            'Income_Growth_Pct': round(income, 2),
            'Urbanization_Pct': round(urban, 1),
            'Ecommerce_Pct': round(ecom, 1),
            'Premium_Share_Pct': round(premium, 1),
            'Sex': SEX,
            'Age_Min': AGE_MIN,
            'Age_Max': AGE_MAX,
        })
        prev = demand

df = pd.DataFrame(rows)
df.to_csv('causal_driven_dataset.csv', index=False)
print(f"Generated {len(df)} rows for {df['Country'].nunique()} countries")
print(f"Columns: {list(df.columns)}")
