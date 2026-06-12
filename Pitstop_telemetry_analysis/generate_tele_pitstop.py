import pandas as pd
import numpy as np

np.random.seed(42)

#Assumptions
laps = 60
pit_lap = 30

tyre_wear = np.zeros(laps) # initialize tyre wear array - tyre wear ramps up, then resets at pit stop

# Generate tyre wear data with pit stop
for i in range(laps): # lap numbers from 1 to 60, i is the lap index
    if i < pit_lap:
        tyre_wear[i] = i / pit_lap # linear wear before pit stop
    else:
        tyre_wear[i] = (i - pit_lap) / (laps - pit_lap) # linear wear after pit stop


time = 71 + tyre_wear * 3 + np.random.normal(0, 0.4, laps) # Base lap time + tyre degradation + small randomness
speed = 210 - tyre_wear * 10 + np.random.normal(0, 2, laps) # Speed drops slightly as tyres wear


# Create DataFrame, i.e. table of data, it's a dictionary-like structure with lap, tyre_wear, time, speed as columns 
df = pd.DataFrame({
    "lap": range(1, laps + 1),
    "tyre_wear": tyre_wear,
    "time": time,
    "speed": speed  
})

df.to_csv("telemetry_lap_pitstop.csv", index=False) # save to CSV
print("Telemetry dataset with pit stop created!")
