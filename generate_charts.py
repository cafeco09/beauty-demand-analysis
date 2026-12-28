#!/usr/bin/env python3
"""
Generate beauty demand charts from causal_driven_dataset.csv.

Usage:
    python generate_charts.py

Requires: pandas, matplotlib, numpy
Outputs charts to outputs/demand_drivers/ and outputs/yoy/
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

def load_data(path='causal_driven_dataset.csv'):
    return pd.read_csv(path)

def plot_demand_drivers(df, country, outdir='outputs/demand_drivers'):
    os.makedirs(outdir, exist_ok=True)
    subset = df[df['Country'] == country].copy()
    
    fig, ax = plt.subplots(figsize=(10.5, 5.8), dpi=140)
    ax.plot(subset['Year'], subset['Demand_Intensity'], 
            color='#1f77b4', linewidth=2.6, marker='o', markersize=4, label='Demand Intensity')
    ax.set_ylabel('Demand Intensity\n(USD Million, standardized sample)', color='#1f77b4', fontsize=9)
    ax.tick_params(axis='y', labelcolor='#1f77b4')
    
    ax2 = ax.twinx()
    ax2.plot(subset['Year'], subset['Income_Growth_Pct'], 
             color='#2ca02c', linewidth=1.8, linestyle='--', marker='s', markersize=3, label='Real Income Growth')
    ax2.plot(subset['Year'], subset['Ecommerce_Pct'], 
             color='#ff7f0e', linewidth=1.8, linestyle='--', marker='^', markersize=3, label='E-commerce Penetration')
    ax2.plot(subset['Year'], subset['Premium_Share_Pct'], 
             color='#d62728', linewidth=1.8, linestyle='--', marker='D', markersize=3, label='Premium Product Share')
    ax2.set_ylabel('Driver Value (%)', fontsize=9)
    
    ax.set_title(f'{country}: Beauty Demand Intensity vs Key Drivers', fontsize=13, fontweight='bold', pad=10)
    ax.set_xlabel('Year', fontsize=10)
    ax.set_xticks(np.arange(2020, 2041, 2))
    ax.tick_params(axis='x', rotation=45)
    ax.grid(True, linestyle='--', alpha=0.35)
    ax.axvline(x=2025, color='gray', linestyle=':', alpha=0.6)
    
    lines1, labels1 = ax.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax.legend(lines1 + lines2, labels1 + labels2, loc='upper left', fontsize=7.5, frameon=True)
    
    fig.text(0.5, 0.01, 
             'Demand Intensity: standardized index for urban women 18–40 (USD million equivalent).  Drivers shown as percentages.',
             ha='center', fontsize=8, style='italic', color='#444444')
    fig.tight_layout(rect=[0, 0.04, 1, 1])
    
    path = f'{outdir}/{country.replace(" ", "_")}_demand_drivers.png'
    fig.savefig(path, dpi=140)
    plt.close()
    print(f'Saved: {path}')

def plot_yoy_drivers(df, country, outdir='outputs/yoy'):
    os.makedirs(outdir, exist_ok=True)
    subset = df[df['Country'] == country].copy()
    yoy = subset[subset['Year'] >= 2021]
    
    fig, ax = plt.subplots(figsize=(10.5, 5.8), dpi=140)
    ax.plot(yoy['Year'], yoy['YoY_Pct'], 
            marker='o', markersize=5, linewidth=2.4, 
            color='#1f77b4', label='YoY Demand Change (%)')
    ax.set_ylabel('YoY Demand Change (%)', color='#1f77b4', fontsize=10)
    ax.tick_params(axis='y', labelcolor='#1f77b4')
    
    ax2 = ax.twinx()
    income_scaled = yoy['Income_Growth_Pct'] * 5
    ax2.plot(yoy['Year'], income_scaled, 
             color='#2ca02c', linewidth=1.8, linestyle='--', 
             marker='s', markersize=3.5, label='Real Income Growth (×5)')
    ax2.plot(yoy['Year'], yoy['Ecommerce_Pct'], 
             color='#ff7f0e', linewidth=1.7, linestyle='--', 
             marker='^', markersize=3, label='E-commerce Penetration (%)')
    ax2.plot(yoy['Year'], yoy['Premium_Share_Pct'], 
             color='#d62728', linewidth=1.7, linestyle='--', 
             marker='D', markersize=3, label='Premium Product Share (%)')
    ax2.set_ylabel('Driver Value (%)  [Income shown ×5]', fontsize=9)
    
    ax.set_title(f'{country}: YoY Demand Change vs Drivers', fontsize=13, fontweight='bold', pad=10)
    ax.set_xlabel('Year', fontsize=10)
    ax.set_xticks(np.arange(2021, 2041, 2))
    ax.tick_params(axis='x', rotation=45)
    ax.grid(True, linestyle='--', alpha=0.35)
    ax.axvline(x=2025, color='gray', linestyle=':', alpha=0.6)
    
    lines1, labels1 = ax.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax.legend(lines1 + lines2, labels1 + labels2, loc='upper left', fontsize=7.5, frameon=True)
    
    fig.text(0.5, 0.01, 
             'Left: YoY % change in Demand Intensity.  Right: Drivers (%).  Income growth rescaled ×5 for visibility.',
             ha='center', fontsize=8, style='italic', color='#444444')
    fig.tight_layout(rect=[0, 0.04, 1, 1])
    
    path = f'{outdir}/{country.replace(" ", "_")}_yoy.png'
    fig.savefig(path, dpi=140)
    plt.close()
    print(f'Saved: {path}')

def main():
    df = load_data()
    countries = df['Country'].unique()
    for c in countries:
        plot_demand_drivers(df, c)
        plot_yoy_drivers(df, c)
    print('All charts generated.')

if __name__ == '__main__':
    main()
