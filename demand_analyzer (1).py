import pandas as pd

df = pd.read_csv("ev_data.csv")

print("Average Demand")
print(df["ChargingDemand"].mean())

print("\nMaximum Demand")
print(df["ChargingDemand"].max())

print("\nMinimum Demand")
print(df["ChargingDemand"].min())

print("\nAverage Temperature")
print(df["Temperature"].mean())