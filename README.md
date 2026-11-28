# Next-Day Heavy Rainfall Prediction for Sylhet

A machine learning project for predicting next-day heavy rainfall in Sylhet, Bangladesh, using historical weather data.

## Project Overview

This project predicts whether heavy rainfall (20 mm or more) will occur on the following day in Sylhet.

The dataset uses ERA5 reanalysis weather data obtained through the Open-Meteo Historical Weather API.

**Important:** ERA5 is reanalysis data, not direct weather-station measurements. This project predicts heavy rainfall, not flooding.

## Study Area and Data

- Location: Sylhet, Bangladesh
- Latitude: 24.8949
- Longitude: 91.8687
- Period: 2000–2025
- Data frequency: Daily
- Heavy rainfall threshold: 20 mm

## Features

- Previous rainfall (1–3 days)
- Rolling rainfall sums (3, 7, 14 and 30 days)
- Humidity and cloud cover
- Pressure change
- Seasonal features

## Machine Learning Models

- Logistic Regression
- Random Forest
- HistGradientBoosting

A Random Forest regression model was also evaluated for rainfall amount prediction.

## Evaluation Strategy

Chronological data splitting was used to avoid future-data leakage:

- Training: 2000–2017
- Validation: 2018–2021
- Testing: 2022–2025

## Test Results

The Random Forest classifier achieved:

| Metric | Result |
|---|---:|
| Precision | 0.558 |
| Recall | 0.733 |
| F1-score | 0.633 |
| ROC-AUC | 0.892 |

The selected classification threshold was 0.426.
### Baseline comparison (Sylhet, test 2022-2025, 1-day lead)

| Method | F1 | Precision | Recall | ROC-AUC |
|---|---|---|---|---|
| Persistence (rain today >= 20 mm) | 0.584 | 0.584 | 0.584 | 0.874 |
| Rule: 3-day rain sum >= 40 mm | 0.561 | 0.463 | 0.713 | 0.851 |
| Climatology (monthly heavy-rain rate) | 0.556 | 0.449 | 0.729 | 0.823 |
| Logistic Regression (tuned) | 0.579 | 0.646 | 0.525 | 0.897 |
| Random Forest (tuned) | 0.633 | 0.558 | 0.733 | 0.892 |

The Random Forest achieved a modestly higher F1 than persistence. Paired 30-day block bootstrap gave a difference of 0.049 (95% CI: 0.026–0.075). A monthly-climatology baseline reached F1 0.556, indicating that seasonality contributes substantially to predictive skill. ROC-AUC differences between the learned models and persistence were relatively small.

### Generalization across Bangladeshi cities

| City | Heavy-rain rate | RF F1 | Persistence F1 | RF ROC-AUC |
|---|---:|---:|---:|---:|
| Sylhet | 0.208 | 0.633 | 0.584 | 0.892 |
| Dhaka | 0.058 | 0.395 | 0.435 | 0.878 |
| Chattogram | 0.073 | 0.519 | 0.500 | 0.917 |
| Rajshahi | 0.049 | 0.336 | 0.296 | 0.870 |
| Rangpur | 0.121 | 0.562 | 0.494 | 0.910 |

RF outperformed persistence in F1 in four of five cities, with small margins in some cases, while persistence performed better in Dhaka.

### Explainability (SHAP)

SHAP analysis on 500 random test days showed that previous-day rainfall, cloud cover, humidity and wind speed increased predicted heavy-rainfall risk, while higher pressure and maximum temperature generally reduced it. Seasonality also influenced predictions. SHAP explains model behaviour, not physical causation.

## Limitations

- The study focuses on one location: Sylhet.
- ERA5 reanalysis data may differ from local station observations.
- The model predicts heavy rainfall, not floods or flood damage.
- Performance may vary across seasons and years.
- Generalization was tested on four other Bangladeshi cities using the same reanalysis source; no station observations were used.
- Thresholds are location-specific.
- Bootstrap intervals resample test days for a fixed trained model; they do not capture training-set variability or other time periods.
- The improvement over simple baselines is modest; much of the predictive skill comes from seasonality.

## Tools and Technologies

- Python
- Google Colab
- Pandas and NumPy
- Matplotlib
- Scikit-learn
- Open-Meteo Historical Weather API

## How to Run

1. Open the notebook in Google Colab.
2. Run the cells from top to bottom.
3. The notebook retrieves historical weather data through the Open-Meteo API.

## Data Source

Open-Meteo Historical Weather API: https://open-meteo.com/

## Author

Aysha Siddika
