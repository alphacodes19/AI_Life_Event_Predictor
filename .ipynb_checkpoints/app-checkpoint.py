import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("life_event.pkl")

def suggest(row):
    suggestions = []

    if row['sleep_7day_avg'] < 7:
        suggestions.append("Sleep 7–8 hours daily.")

    if row['stress_7day_avg'] > 3:
        suggestions.append("Try meditation and take short breaks.")

    if row['calorie_balance_7day'] < -1500:
        suggestions.append("Increase protein intake and balance meals.")

    return suggestions


st.title("Simple Burnout Risk Predictor")

sleep_7day_avg = st.number_input("7-Day Avg Sleep")
sleep_dept = st.number_input("Sleep Debt")
steps_7day_avg = st.number_input("7-Day Avg Steps")
calorie_balance = st.number_input("Daily Calorie Balance")
calorie_balance_7day = st.number_input("Weekly Calorie Balance")
stress_7day_avg = st.number_input("7-Day Avg Stress")

if st.button("Predict Burnout Risk"):

    input_data = pd.DataFrame([[
        sleep_7day_avg,
        sleep_dept,
        steps_7day_avg,
        calorie_balance,
        stress_7day_avg,
        calorie_balance_7day
    ]], columns=[
        'sleep_7day_avg',
        'sleep_dept',
        'steps_7day_avg',
        'calorie_balance',
        'stress_7day_avg',
        'calorie_balance_7day'
    ])

    prob = model.predict_proba(input_data)[0][1]
    risk = prob * 100

    st.metric("Burnout Risk (%)", f"{risk:.2f}%")

    #suggestions
    suggestions = suggest(input_data.iloc[0])

    if suggestions:
        st.subheader("Personalized Suggestions:")
        for s in suggestions:
            st.write("•", s)
            
    if risk > 70:
        st.error("High Risk")
    elif risk > 40:
        st.warning("Moderate Risk")
    else:
        st.success("Low Risk")