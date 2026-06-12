import pandas as pd
import numpy as np

np.random.seed(42)

laps = 60

# Generate lap data
data = {
    "lap": range(1, laps + 1),
    "tyre_wear": np.linspace(0, 1.0, laps),
}

# Base lap time + tyre degradation + small randomness
data["time"] = 71 + data["tyre_wear"] * 3 + np.random.normal(0, 0.4, laps)

# Speed drops slightly as tyres wear
data["speed"] = 210 - data["tyre_wear"] * 10 + np.random.normal(0, 2, laps)

df = pd.DataFrame(data)
df.to_csv("telemetry_lap_pred.csv", index=False)

print("Telemetry dataset created!")
