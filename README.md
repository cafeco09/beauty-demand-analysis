# Beauty Demand Analysis

Causal-driven analysis of beauty and personal care demand intensity across major economies (2020–2040).

## Countries
USA, UK, South Korea, Japan, China, India, Indonesia, Vietnam

## Dataset
`causal_driven_dataset.csv` contains:
- Demand Intensity (standardized index for urban women 18–40, USD million equivalent)
- Year-over-year change and percentage change
- Real Income Growth (%)
- Urbanization (%)
- E-commerce Penetration (%)
- Premium Product Share (%)

## Income Growth Accuracy
`income_accuracy.csv` reports Pearson correlation, R², and MAE between real income growth and demand intensity for each country.

Income growth shows moderate to strong negative correlation with demand intensity in mature markets (demand continues rising via e-commerce and premiumisation while income growth remains stable or declines).

## Driver Significance
`driver_significance.csv` contains Pearson correlations and p-values for each driver against demand intensity by country.

## Charts
Per-country charts (Demand Intensity vs Income Growth, E-commerce Penetration, Premium Share) are available in the conversation history. Each chart includes explicit unit definitions.

## Units
- **Demand Intensity**: Standardized index for urban women 18–40 (USD million equivalent)
- **Drivers**: Percentages (real income growth rate, e-commerce penetration, premium product share)
