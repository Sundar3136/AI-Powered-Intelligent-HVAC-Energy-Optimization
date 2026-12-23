
# HVAC Cooling Load Calculation

indoor_temp = 24
outdoor_temp = 35

wall = 1200
people = 450
equipment = 600
lighting = 300

ventilation = 0.05 * 1005 * (outdoor_temp - indoor_temp)

cooling_load = (wall + people + equipment + lighting + ventilation) / 1000

cop = 3.5
power = cooling_load / cop

print("HVAC COOLING LOAD REPORT")
print("Cooling Load:", round(cooling_load, 3), "kW")
print("AC Power:", round(power, 3), "kW")
