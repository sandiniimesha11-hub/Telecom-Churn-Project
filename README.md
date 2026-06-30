# Telecom Customer Churn Analytics Platform

An end-to-end Machine Learning web application that predicts customer churn and provides business insights through an interactive Streamlit dashboard. The platform helps identify customers who are likely to leave a telecom service, enabling proactive customer retention strategies.

---

## Project Overview

Customer churn is one of the major challenges faced by telecom companies. This project demonstrates a complete Data Science workflow, including data preprocessing, exploratory data analysis, machine learning model development, evaluation, and deployment.

The project covers:

- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Machine Learning Model Training
- Model Evaluation
- Streamlit Web Application Development

---
## Application Preview

### Dashboard View

![Dashboard](screenshots/dashboard.png)

---

### Prediction Result View 1
![Prediction](screenshots/prediction.png)

---

### Prediction Result View 2

![Prediction Result](screenshots/predictionb.png)

## Features

- Real-time customer churn prediction
- Churn probability estimation
- Customer risk categorization
- Interactive dashboard
- Business insights and retention recommendations
- Modern and responsive Streamlit interface

---

## Machine Learning Models

Two machine learning models were trained and evaluated.

| Model | Accuracy |
|--------|----------|
| Logistic Regression | 77.9% |
| Random Forest | 79.1% |

The Random Forest model was selected as the final model because it achieved the best overall performance for churn prediction.

---

## Technologies Used

### Programming Language

- Python

### Data Analysis

- Pandas
- NumPy

### Machine Learning

- Scikit-learn

### Data Visualization

- Matplotlib

### Web Framework

- Streamlit

---

## Project Structure

```text
Telecom-Churn-Project/
│
├── app/
│   └── app.py
│
├── data/
│   └── WA_Fn-UseC_-Telco-Customer-Churn.csv
│
├── models/
│   ├── logistic_regression.pkl
│   └── random_forest.pkl
│
├── notebooks/
│   └── churn_analysis.ipynb
│
├── .gitignore
├── README.md
├── requirements.txt
└── LICENSE
```

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/sandiniimesha11-hub/Telecom-Churn-Project.git
cd Telecom-Churn-Project
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app/app.py
```

The application will start locally and open in your default web browser.

---

## Dataset

This project uses the **IBM Telco Customer Churn Dataset**, which contains customer demographic information, account details, subscribed services, billing information, and churn status.

Dataset Source:
https://www.kaggle.com/datasets/blastchar/telco-customer-churn

---

## Business Value

This application enables telecom companies to:

- Predict customers who are likely to churn
- Prioritize customer retention campaigns
- Support data-driven business decisions
- Improve customer retention strategies

---

## Future Improvements

- Deploy the application using Streamlit Community Cloud
- Improve model performance using advanced ensemble methods
- Integrate SHAP for model explainability
- Connect to a live database
- Add interactive business dashboards

---

## Author

**Sandini Imesha**

Bachelor of Science (Honours) in Information Technology  
Specialization in Data Science  
Sri Lanka Institute of Information Technology (SLIIT)