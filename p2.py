import numpy as np
# Generate 30 Days Temperature Data
np.random.seed(0)  
temperature = np.random.randint(25, 45, 30)

days = np.arange(1, 31)

print("WEATHER DATA ANALYSIS\n")

print("Temperature Data (30 Days):")
print(temperature)
# Average Temperature
avg_temp = np.mean(temperature)
print(f"\nAverage Temperature: {avg_temp:.2f}°C")
# Hottest & Coldest Day
hottest_day = np.argmax(temperature)
coldest_day = np.argmin(temperature)

print(f"Hottest Day: Day {hottest_day + 1} "
      f"with {temperature[hottest_day]}°C")

print(f"Coldest Day: Day {coldest_day + 1} "
      f"with {temperature[coldest_day]}°C")
#  Days Above Average
above_avg_days = np.sum(temperature > avg_temp)
print(f"\nNumber of Days Above Average: {above_avg_days}")
# Heatwave Detection (Temp > 40°C)
heatwave_days = np.sum(temperature > 40)

if heatwave_days > 0:
    print(f"\nHeatwave Alert! {heatwave_days} days above 40°C")
else:
    print("\nNo Heatwave Detected")

#  Standard Deviation (Weather Stability)
std_dev = np.std(temperature)
print(f"\nTemperature Standard Deviation: {std_dev:.2f}")

print("\nANALYSIS COMPLETE ")