import pickle
import pandas as pd

model = pickle.load(
    open("ev_model.pkl", "rb")
)

vehicles = 250
temperature = 35
hour = 18
daytype = 1

sample = pd.DataFrame([[
    vehicles,
    temperature,
    hour,
    daytype
]], columns=[
    "Vehicles",
    "Temperature",
    "Hour",
    "DayType"
])

prediction = model.predict(sample)

print(
    "Predicted Charging Demand:",
    round(prediction[0], 2)
)