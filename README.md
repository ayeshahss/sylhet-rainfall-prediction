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

## Limitations

- The study focuses on one location: Sylhet.
- ERA5 reanalysis data may differ from local station observations.
- The model predicts heavy rainfall, not floods or flood damage.
- Performance may vary across seasons and years.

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
