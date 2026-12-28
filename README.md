# Beauty Demand Intensity Analysis (2020–2040)

Causal-driven analysis of beauty/personal care demand intensity across five major markets: **USA**, **South Korea**, **Japan**, **China**, and **India**.

## Scope

- Standardized sample: demand intensity per 1 million urban women aged 18–40
- Historical period: 2020–2025
- Projections: 2026–2040
- Drivers modeled: real income growth, e-commerce penetration, premiumisation, urbanization

## Key Findings

| Country | 2025 Demand | 2040 Demand | CAGR (2025–40) |
|---------|-------------|-------------|-----------------|
| USA | ~497 | ~748 | ~2.8% |
| South Korea | ~424 | ~690 | ~3.3% |
| Japan | ~309 | ~367 | ~1.2% |
| China | ~145 | ~439 | ~7.7% |
| India | ~49 | ~269 | ~12.0% |

- **Income growth** is the dominant driver (79–97% of explained variation).
- Emerging markets (India, China) show the highest percentage growth from a low base.
- Mature markets (USA, South Korea, Japan) have high absolute demand but slower growth.

## Datasets

- `data/recalibrated_dataset.csv` — Final model with year-by-year demand, YoY change, and income growth
- `data/causal_driven_dataset.csv` — Earlier causal model with full driver fields

## Methodology

Demand growth is modeled as a function of:
- Income growth elasticity (country-specific)
- Changes in e-commerce penetration
- Premiumisation share
- Urbanization
- Small residual variation

Elasticities were recalibrated to better match historical anchors (2020–2025).

## License

MIT
