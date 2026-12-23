
import pandas as pd

data = pd.read_csv("hvac_data.csv")

print("HVAC DATASET")
print(data)

print("\nAverage Energy:", data["energy_kwh"].mean(), "kWh")


print("\nMissing Values:")
print(data.isnull().sum())
