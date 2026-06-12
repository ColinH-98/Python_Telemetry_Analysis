
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("telemetry_lap_pitstop.csv")

# Linear regression: lap time vs tyre wear
slope, intercept = np.polyfit(df["tyre_wear"], df["time"], 1)
df["predicted_time"] = slope * df["tyre_wear"] + intercept


fig, ax1 = plt.subplots()

# Actual vs predicted lap time
ax1.plot(df["lap"], df["time"], alpha=0.4, label="Actual Lap Time")
ax1.plot(df["lap"], df["predicted_time"], linewidth=2, label="Predicted Lap Time")

ax1.set_xlabel("Lap")
ax1.set_ylabel("Lap Time (s)")

# Pit stop marker
pit_lap = 30
ax1.axvline(pit_lap, linestyle="--", linewidth=2)
ax1.text(pit_lap + 0.5, df["time"].min(), "Pit Stop", rotation=90)

# Tyre wear
ax2 = ax1.twinx()
ax2.plot(df["lap"], df["tyre_wear"], linestyle="--", label="Tyre Wear")
ax2.set_ylabel("Tyre Wear")

plt.title("Lap Time Prediction with Pit Stop Tyre Reset")
fig.legend(loc="upper right")
plt.grid(True)
plt.show()