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

## Major Findings & Conclusions

* A **complete end-to-end Machine Learning pipeline** was implemented, covering data preprocessing, feature engineering, model comparison, hyperparameter tuning, explainability analysis, and a comparative Deep Learning approach.

* Among all evaluated models, the **Random Forest Regressor** emerged as the **best-fit model** after hyperparameter tuning, achieving strong predictive performance (**RMSE ≈ 0.59, R² ≈ 0.76**). Its ability to capture **non-linear relationships** made it particularly effective for this structured tabular dataset.

* **Explainability analysis using SHAP** revealed that **appliance type**, **outdoor temperature**, and **time-related features** are the most influential drivers of household energy consumption. These insights align well with real-world energy usage patterns, reinforcing the model’s reliability and interpretability.

* A **simple Artificial Neural Network (ANN)** was developed as a benchmark Deep Learning model. While it showed stable training behavior, it **did not significantly outperform the tuned Random Forest**, highlighting that tree-based models can be more effective than deep learning for tabular data with limited complexity.

* For better user experience and interpretability, **time was categorized into intuitive periods** (e.g., Morning, Afternoon, Evening, Night). This improved usability without altering the trained model.

* The final **Random Forest model was deployed using a Streamlit application**, allowing users to interactively select appliance types via a dropdown and visualize predicted energy consumption. This demonstrates the project’s **practical applicability and deployment readiness** in a real-world smart energy management context.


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
