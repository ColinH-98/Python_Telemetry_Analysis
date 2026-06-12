import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("telemetry_lap_pred.csv")

# ----- Linear regression: time vs tyre wear -----
coeffs = np.polyfit(df["tyre_wear"], df["time"], 1) # degree 1 for linear, returns slope and intercept
slope, intercept = coeffs

# Create predicted times based on tyre wear
df["predicted_time"] = slope * df["tyre_wear"] + intercept

# ----- Error analysis ----- Answers the question: how good is our lap time prediction?
df['error'] = df['time'] - df['predicted_time']  # error = actual - predicted
df['abs_error'] = df['error'].abs() # absolute error - size of mistake, ignores direction
mean_abs_error = df['abs_error'].mean()
max_error = df['abs_error'].max()
print(f"Mean Absolute Error: {mean_abs_error:.2f} s") # formatted to 2 decimal places
print(f"Max Error: {max_error:.3f} s") # formatted to 3 decimal places


# Fastest lap
fastest_time = df["time"].min()
fastest_lap = df.loc[df["time"].idxmin(), "lap"]

# ----- Plot -----
fig, ax1 = plt.subplots()

# Actual lap times
ax1.plot(df["lap"], df["time"], alpha=0.4, label="Actual Lap Time", color="blue")

# Predicted lap times
ax1.plot(df["lap"], df["predicted_time"], linewidth=2, label="Predicted Lap Time", color="black")

ax1.set_xlabel("Lap", fontsize=14)
ax1.set_ylabel("Lap Time (s)", fontsize=14)

# Tyre wear
ax2 = ax1.twinx()
ax2.plot(df["lap"], df["tyre_wear"], linestyle="--", label="Tyre Wear", color="red")
ax2.set_ylabel("Tyre Wear 0 = New, 1 = Worn", fontsize=14)

# Pit stop marker
pit_lap = 28
ax1.axvline(pit_lap, linestyle=":", linewidth=2)
ax1.text(pit_lap + 0.5, df["time"].min(), "Pit Stop", rotation=90)

# Adjust tick label sizes
ax1.tick_params(axis='both', labelsize=12)
ax2.tick_params(axis='y', labelsize=12)

# Put grid on both axes - replaces plt.grid(True)
ax1.grid(True, which='both', axis='both')

plt.title(" Telemetry Lap Time Prediction Based on Tyre Wear", fontsize=14)
fig.legend(loc="upper center", fontsize=14)
plt.show()

