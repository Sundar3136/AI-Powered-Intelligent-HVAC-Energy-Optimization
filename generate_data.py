
import pandas as pd
import random

data = []

for i in range(500):
    outdoor = random.randint(28, 40)
    indoor = random.randint(23, 29)
    humidity = random.randint(40, 80)
    occupancy = random.randint(0, 10)
    setpoint = random.randint(22, 26)
    hours = random.randint(1, 8)

    cooling = (max(outdoor - setpoint, 0) * 0.12
               + max(indoor - setpoint, 0) * 0.08
               + humidity * 0.015
               + occupancy * 0.10 + 0.5)

    energy = cooling * hours / 3.5 + random.uniform(-0.1, 0.1)

    data.append([outdoor, indoor, humidity,
                 occupancy, setpoint, hours, round(max(energy, 0), 2)])

df = pd.DataFrame(data, columns=[
    "outdoor_temp", "indoor_temp", "humidity",
    "occupancy", "setpoint", "hours", "energy_kwh"
])

df.to_csv("simulated_hvac_data.csv", index=False)

print("Dataset created successfully!")
print("Total records:", len(df))
print(df.head())
