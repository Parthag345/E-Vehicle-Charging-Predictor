import streamlit as st
import pickle
import pandas as pd

model = pickle.load(
    open("ev_model.pkl", "rb")
)

st.title(
    "EV Charging Demand Predictor"
)

vehicles = st.number_input(
    "Number of Vehicles",
    0,
    1000,
    200
)

temperature = st.slider(
    "Temperature",
    15,
    50,
    30
)

hour = st.slider(
    "Hour",
    0,
    23,
    18
)

daytype = st.selectbox(
    "Day Type",
    [0,1]
)

if st.button("Predict"):

    sample = pd.DataFrame([[
        vehicles,
        temperature,
        hour,
        daytype
    ]],
    columns=[
        "Vehicles",
        "Temperature",
        "Hour",
        "DayType"
    ])

    result = model.predict(sample)

    st.success(
        f"Predicted Demand: {result[0]:.2f}"
    )