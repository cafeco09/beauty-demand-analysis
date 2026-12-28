# Beauty Demand Analysis

Causal-driven analysis of beauty and personal care demand intensity across major economies (2020–2040).

## Countries
USA, UK, South Korea, Japan, China, India, Indonesia, Vietnam

## Dataset
`causal_driven_dataset.csv` contains year-by-year data for all countries:
- **Demand Intensity**: Standardized index for urban women 18–40 (USD million equivalent)
- **YoY_Change / YoY_Pct**: Year-over-year absolute and percentage change in demand
- **Income_Growth_Pct**: Real income growth rate (%)
- **Urbanization_Pct**: Urbanization rate (%)
- **Ecommerce_Pct**: E-commerce penetration (%)
- **Premium_Share_Pct**: Premium product share (%)

## Units
- **Demand Intensity**: Standardized index for the urban women 18–40 sample, expressed in USD million equivalent.
- **Drivers**: Shown as percentages (real income growth rate, e-commerce penetration, premium product share).
- On YoY charts, income growth is rescaled ×5 for visual clarity; actual values remain in the 1–6% range.

## Charts
Per-country charts are generated in two sets:

### Demand Intensity vs Drivers
Shows demand intensity (left axis) against income growth, e-commerce penetration, and premium share (right axis).
- Solid blue line: Demand Intensity
- Dashed lines: Drivers
- Vertical dotted line marks 2025 (historical vs projected)

### YoY Demand Change vs Drivers
Shows year-over-year percentage change in demand (left axis) against the same drivers (right axis).
- Income growth is plotted ×5 so its variation is visible alongside higher-magnitude drivers.

Charts are available in the conversation artifacts and can be regenerated from the dataset.

## Income Growth Accuracy
`income_accuracy.csv` reports Pearson correlation, R², and MAE between real income growth and demand intensity for each country.

Income growth shows moderate to strong negative correlation with demand intensity in mature markets (demand continues rising via e-commerce and premiumisation while income growth remains stable or declines).

## Driver Significance
`driver_significance.csv` contains Pearson correlations and p-values for each driver against demand intensity by country. Most drivers are statistically significant (p < 0.001) across countries.

## Notes
- Data covers 2020–2040 with projections after 2025.
- Standardized sample: urban women aged 18–40.
- Income growth rates are recalibrated to align with realistic IMF-style trajectories (mature markets ~0.7–2.4%, emerging markets ~4.2–6.3%).
