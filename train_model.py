
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

data = pd.read_csv("simulated_hvac_data.csv")

x = data.drop("energy_kwh", axis=1)
y = data["energy_kwh"]

a, b, c, d = train_test_split(x, y, test_size=0.2)

model = RandomForestRegressor()
model.fit(a, c)

result = model.predict(b)

print("Actual Energy:", d.values[:5])
print("Predicted Energy:", result[:5])
print("AI Model Trained Successfully!")



from sklearn.metrics import mean_absolute_error

error = mean_absolute_error(d, result)

print("Prediction Error:", round(error, 3), "kWh")



# Energy Optimization

options = []

for temp in [23, 24, 25, 26]:
    test = pd.DataFrame([[35, 26, 60, 4, temp, 5]],
                        columns=x.columns)

    energy = model.predict(test)[0]
    options.append((temp, energy))

best = min(options, key=lambda item: item[1])

print("\nHVAC OPTIMIZATION")
print("Best Setpoint:", best[0], "C")
print("Predicted Energy:", round(best[1], 2), "kWh")



# Energy Comparison

normal = pd.DataFrame([[35, 26, 60, 4, 24, 5]],
                      columns=x.columns)

normal_energy = model.predict(normal)[0]

best_energy = best[1]

saving = normal_energy - best_energy

percentage = (saving / normal_energy) * 100

print("\nENERGY COMPARISON")
print("Normal Energy:", round(normal_energy, 2), "kWh")
print("Optimized Energy:", round(best_energy, 2), "kWh")
print("Estimated Saving:", round(saving, 2), "kWh")
print("Saving Percentage:", round(percentage, 2), "%")


import pandas as pd
import matplotlib.pyplot as plt


labels = ["Normal AC", "Optimized AC"]

values = [normal_energy, best_energy]

plt.bar(labels, values)

plt.title("HVAC Energy Comparison")
plt.xlabel("AC Type")
plt.ylabel("Energy (kWh)")

plt.show()