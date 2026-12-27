import streamlit as st
import pandas as pd
import joblib
import os

# Page Configuration
st.set_page_config(
    page_title="Titanic Survival Predictor",
    page_icon="🚢",
    layout="centered"
)

# Feature order must match model training
FEATURES = ["pclass", "sex", "age", "fare"]

# Load trained model
@st.cache_resource
def load_model():
    return joblib.load("model.joblib")


# Application Header
st.title("🚢 Titanic Survival Predictor")

st.write(
    "Predict the estimated survival probability "
    "of a Titanic passenger using Machine Learning."
)

st.divider()

# Passenger Information
st.subheader("Enter Passenger Details")

pclass = st.selectbox(
    "Passenger Class",
    [1, 2, 3]
)

sex = st.radio(
    "Gender",
    ["Female", "Male"],
    horizontal=True
)

age = st.slider(
    "Passenger Age",
    min_value=1,
    max_value=80,
    value=30
)

fare = st.slider(
    "Ticket Fare (£)",
    min_value=0,
    max_value=500,
    value=30
)

# Prediction Button
if st.button("🔍 Predict Survival", use_container_width=True):

    try:
        if not os.path.exists("model.joblib"):
            st.error("Model file is missing. Please add model.joblib.")
            st.stop()

        model = load_model()

        # Encode gender
        sex_encoded = 1 if sex == "Female" else 0

        # Prepare input in the same feature order
        input_data = pd.DataFrame(
            [[pclass, sex_encoded, age, fare]],
            columns=FEATURES
        )

        # Predict probability
        probability = model.predict_proba(input_data)[0][1]

        st.divider()
        st.subheader("Prediction Result")

        st.metric(
            "Estimated Survival Probability",
            f"{probability:.1%}"
        )

        if probability >= 0.5:
            st.success("The model predicts: Likely to Survive")
        else:
            st.warning("The model predicts: Unlikely to Survive")

        st.progress(float(probability))

    except FileNotFoundError:
        st.error("Model file not found. Please check your project folder.")

    except Exception as e:
        st.error(f"Something went wrong: {e}")

st.divider()

st.caption(
    "Educational Machine Learning project using the historical Titanic dataset. "
    "This prediction is for learning purposes only, not real-world advice."
)

st.caption("Developed by KAMAL DATA ANALYTICS")
