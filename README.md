# Smart Energy Consumption Prediction

## Project Overview

This project predicts household appliance energy consumption using supervised machine learning techniques. The model leverages appliance type, temporal factors, environmental conditions, and household characteristics to provide accurate energy consumption estimates. The goal is to support **efficient energy management** and promote **sustainable smart home practices**.

---

## Dataset

The dataset contains records of household appliances, their energy consumption, timestamps, outdoor temperature, season, and household size.

**Columns:**

* `Home ID` – Unique identifier for each household
* `Appliance Type` – Type of appliance (Fridge, Oven, Dishwasher, etc.)
* `Energy Consumption (kWh)` – Target variable
* `Time` – Timestamp of measurement
* `Date` – Date of measurement
* `Outdoor Temperature (°C)` – Environmental condition
* `Season` – Season when measurement was taken
* `Household Size` – Number of people in the household

---

## Project Structure

1. **Problem Statement** – Define the energy prediction problem and its importance.
2. **Dataset Description** – Overview and preprocessing of the dataset.
3. **Exploratory Data Analysis (EDA)** – Distribution, correlation, and outlier analysis.
4. **Feature Engineering** – Encoding categorical variables, creating `Time of Day` feature.
5. **Machine Learning Models Evaluated** – Linear Regression, KNN, Decision Tree, Random Forest, SVM.
6. **Hyperparameter Tuning** – GridSearchCV for the best model (Random Forest).
7. **Model Explainability** – SHAP summary and feature importance plots.
8. **Deep Learning Model** – Simple ANN for comparison.
9. **Conclusion & Limitations** – Insights, model performance, and potential improvements.

---

## How to Run

1. Clone the repository.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the Jupyter Notebook to train and evaluate models:

```bash
jupyter notebook smart_energy_consumption_prediction.ipynb
```

4. **Streamlit App:** Launch the interactive predictor:

```bash
streamlit run app.py
```

* Select **Appliance Type**, **Time of Day**, **Season**, **Outdoor Temperature**, and **Household Size**.
* Click **Predict** to see energy consumption in kWh.

---

## Major Findings

* Random Forest is the **best-performing model**, achieving the lowest RMSE and highest R².
* Appliance type and time of day are the **most influential features**.
* Categorizing time into **“Morning”, “Afternoon”, etc.** improves interpretability for users.
* ANN performed reasonably but did not surpass Random Forest in prediction accuracy.

---

## Dependencies

* Python 3.10+
* pandas
* numpy
* scikit-learn
* matplotlib
* seaborn
* shap
* joblib
* streamlit

---

## Future Work

* Include **appliance usage duration** to improve predictions.
* Explore **ensemble DL models** for better generalization.
* Deploy the Streamlit app to **Streamlit Cloud** for public access.

---

## Author

**Suvaranamaliya Jothibabu**
