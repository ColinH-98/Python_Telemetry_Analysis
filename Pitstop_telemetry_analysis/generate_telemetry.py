import pandas as pd
import numpy as np

np.random.seed(42) # for reproducibility, ensures same random numbers each run

laps = 60 

# Generate lap times around a base time with some random variation
# Generate lap using a dictionary
data = {                       
    "lap": range(1, laps + 1), # lap numbers from 1 to 60
    "tyre_wear": np.linspace(0, 1.0, laps),  # linear tyre wear from 0 to 1
}


# Base lap time and tyre degradation and small randomness
data["time"] = 71 + data["tyre_wear"] * 3 + np.random.normal(0, 0.4, laps)     # base time + tyre effect + noise

df = pd.DataFrame(data) # create DataFrame from data dictionary
df.to_csv("telemetry_lap_data.csv", index=False) # save to CSV

print("Telemetry dataset created!")

