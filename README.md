# 🚢 Titanic Survival Prediction App

An interactive Machine Learning web application built using Python and Streamlit that predicts the estimated survival probability of a Titanic passenger based on passenger details.

## 📌 Project Overview

This project deploys a trained Decision Tree Classifier into an interactive web application.

Users can enter passenger information and receive an estimated survival probability instantly.

The model was trained using the historical Titanic dataset.

## 🎯 Project Objectives

- Deploy a trained Machine Learning model.
- Build an interactive web interface using Streamlit.
- Load a saved model using Joblib.
- Accept user inputs through interactive widgets.
- Generate real-time survival predictions.
- Display prediction probability clearly.
- Prepare the application for cloud deployment.

## 🛠️ Technologies Used

- Python 3.12
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Seaborn

## 📊 Dataset Information

**Dataset:** Titanic Dataset

The model uses four input features:

| Feature | Description |
|---|---|
| pclass | Passenger ticket class |
| sex | Gender (Female = 1, Male = 0) |
| age | Passenger age |
| fare | Ticket fare |

**Target Variable:** `survived`

- 0 = Did not survive
- 1 = Survived

## 🤖 Machine Learning Model

**Algorithm:** Decision Tree Classifier

Model configuration:
- Maximum Depth: 4
- Random State: 42
- Training/Test Split: 80/20
- Baseline Accuracy: 59.44%
- Decision Tree Test Accuracy: 79.72%

The trained model is saved as `model.joblib` and loaded by the Streamlit application.

## 💻 Application Features

1. Passenger class selection.
2. Gender selection.
3. Interactive age slider.
4. Ticket fare slider.
5. One-click survival prediction.
6. Estimated survival probability.
7. Visual prediction result.
8. Friendly error handling for missing model files.

## 📁 Project Structure

```text
Titanic-Survival-Prediction-App/
│
├── app.py
├── model.joblib
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to Project Folder

```bash
cd Titanic-Survival-Prediction-App
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

### 5. Open in Browser

```text
http://localhost:8501
```

## 📈 Sample Prediction

Example passenger details:

| Input | Value |
|---|---|
| Passenger Class | 1 |
| Gender | Female |
| Age | 25 |
| Fare | 100 |

**Example Output:**
- Estimated Survival Probability: 95.9%
- Model Prediction: Likely to Survive

*This is an example output from the application.*

## 🚀 Deployment

The application is designed for deployment using Streamlit Community Cloud.

Deployment platform: Streamlit Community Cloud

Live Application: Coming Soon

## 🎓 Key Learnings

- Deploying a trained Machine Learning model.
- Building interactive applications with Streamlit.
- Saving and loading ML models using Joblib.
- Handling user inputs.
- Generating prediction probabilities.
- Managing Python dependencies.
- Preparing a project for cloud deployment.

## ⚠️ Disclaimer

This application is an educational Machine Learning project based on historical Titanic passenger data.

Predictions are intended for learning and demonstration purposes only. They should not be treated as factual historical conclusions or real-world advice.

## 👨‍💻 Author

**Junaid Hasan Kamal**

BCA – Data Analytics

Interests:
- Data Analytics
- Machine Learning
- Python
- Artificial Intelligence

---

⭐ Built as part of my Data Science & AI practical learning journey.
