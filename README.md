# Smart Energy Consumption Prediction 🏠⚡

## Project Overview

This project aims to **predict household appliance energy consumption (kWh)** using machine learning techniques. Accurate energy consumption predictions can help households optimize energy usage, reduce electricity costs, and support sustainable smart home practices.

The project implements a full ML pipeline including:

- Data preprocessing and feature engineering
- Model comparison (Linear Regression, KNN, Decision Tree, Random Forest, SVM)
- Hyperparameter tuning
- Model explainability using SHAP
- Benchmarking with a simple Artificial Neural Network (ANN)
- Deployment using a **Streamlit app** for interactive predictions

---

## Dataset

The dataset contains records of household energy consumption for various appliances.

| Home ID | Appliance Type | Energy Consumption (kWh) | Time  | Date       | Outdoor Temperature (°C) | Season | Household Size |
| ------- | -------------- | ------------------------ | ----- | ---------- | ------------------------ | ------ | -------------- |
| 94      | Fridge         | 0.2                      | 21:12 | 02-12-2023 | -1                       | Fall   | 2              |
| 435     | Oven           | 0.23                     | 20:11 | 06-08-2023 | 31.1                     | Summer | 5              |
| 466     | Dishwasher     | 0.32                     | 06:39 | 21-11-2023 | 21.3                     | Fall   | 3              |
| 496     | Heater         | 3.92                     | 21:56 | 21-01-2023 | -4.2                     | Winter | 1              |

### Features

- **Appliance Type** – categorical
- **Time, Date** – temporal
- **Outdoor Temperature (°C)** – numerical
- **Season** – categorical
- **Household Size** – numerical

**Target:** Energy Consumption (kWh)

**Problem Type:** Regression

---

## Key Steps in the Project

1. **Exploratory Data Analysis (EDA)**
   - Checked for missing values and data quality
   - Visualized target distribution and energy consumption by appliance type

2. **Feature Engineering**
   - Extracted **Hour, Month, DayOfWeek** from temporal features
   - One-hot encoded categorical features
   - Standardized numeric features

3. **Model Training & Evaluation**
   - Models evaluated: Linear Regression, KNN, Decision Tree, Random Forest, SVM
   - Metrics: RMSE, R²
   - Best model before tuning: Random Forest

4. **Hyperparameter Tuning**
   - GridSearchCV used to tune Random Forest parameters
   - Tuned model achieved **RMSE ≈ 0.59**, **R² ≈ 0.76**

5. **Explainability**
   - Used **SHAP** to identify feature importance
   - Top features influencing energy consumption:
     - Appliance Type
     - Outdoor Temperature
     - Time-related features (Hour, Month, DayOfWeek)

6. **Deep Learning Benchmark**
   - Built a simple ANN for comparison
   - ANN performed well but did not outperform the tuned Random Forest

7. **Deployment**
   - Deployed the tuned Random Forest model via a **Streamlit web app**
   - Users can select appliance type, season, time of day, outdoor temperature, and household size to predict energy consumption

---

## Streamlit App Usage

1. Install dependencies:

```bash
pip install -r requirements.txt
