from fastapi import FastAPI
import pickle
import pandas as pd

app = FastAPI()

model = pickle.load(
    open("ev_model.pkl", "rb")
)

@app.get("/predict")

def predict(
    vehicles: int,
    temperature: float,
    hour: int,
    daytype: int
):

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

    return {
        "Predicted_Demand":
        round(result[0], 2)
    }