import pandas as pd
import pickle

from sklearn.ensemble import RandomForestRegressor

df = pd.read_csv("ev_data.csv")

X = df[[
    "Vehicles",
    "Temperature",
    "Hour",
    "DayType"
]]

y = df["ChargingDemand"]

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

pickle.dump(
    model,
    open("ev_model.pkl", "wb")
)

print("Model Trained Successfully")