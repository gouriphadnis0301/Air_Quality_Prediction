# Air Quality Prediction Project

## Overview
The Air Quality Prediction project aims to predict the **Air Quality Index (AQI)** for different cities based on pollutant concentrations. AQI is a crucial measure of air pollution that indicates how clean or polluted the air is, helping people and authorities take necessary actions.

The project uses **historical air quality data** including pollutants like PM2.5, PM10, NO, NO2, SO2, CO, and O3 to train machine learning models that can predict AQI for a city or region.

---

## Dataset
The dataset `city_day.csv` contains daily air quality measurements for multiple cities. The main columns include:

| Column | Description |
|--------|-------------|
| date   | Date of measurement |
| city   | Name of the city |
| PM2.5  | Particulate matter 2.5 microns |
| PM10   | Particulate matter 10 microns |
| NO     | Nitric Oxide concentration |
| NO2    | Nitrogen Dioxide concentration |
| SO2    | Sulfur Dioxide concentration |
| CO     | Carbon Monoxide concentration |
| O3     | Ozone concentration |
| AQI    | Air Quality Index (target variable) |

**Note:** Missing values in the dataset are handled during preprocessing.

---

## Features and Target
**Input features (X):**

- PM2.5, PM10, NO, NO2, SO2, CO, O3

**Target (y):**

- AQI (Air Quality Index)

These features represent pollutant concentrations in the air, which directly impact the AQI.

---

## Preprocessing Steps
1. **Handling Missing Values:** All missing pollutant values were filled with numeric placeholders based on dataset statistics or mean values.
2. **Correct Data Types:** Ensured all numeric columns are of `float` type to avoid errors during modeling.
3. **Feature Selection:** Selected pollutant columns as input features (X) and AQI as target (y).
4. **Train-Test Split:** Dataset split into training and testing sets for model evaluation.

---

## Machine Learning Models Used
- **Linear Regression:** Predicts AQI based on linear relationships between pollutants and AQI.
- **Random Forest Regressor (Optional):** Can be used for non-linear relationships and better accuracy.

**Model Training Example:**
```python
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

X = data[['PM2.5','PM10','NO','NO2','CO','SO2','O3']]
y = data['AQI']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

reg1 = LinearRegression()
reg1.fit(X_train, y_train)
