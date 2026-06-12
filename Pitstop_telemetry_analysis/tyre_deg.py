import pandas as pd
import matplotlib.pyplot as plt



df = pd.read_csv("tyre_deg.csv")
print(df)

# Identify fastest lap
fastest_time = df['time'].min()
fastest_idx = df['time'].idxmin() # - get index of fastest lap - it's location in DataFrame
fastest_lap = df.loc[fastest_idx, 'lap']  # - get lap number of fastest lap

fig, ax1 = plt.subplots() # - create figure and axis

# Lap time 
ax1.plot(df['lap'], df['time'], marker='o', label='Lap Time') # - plot lap time
ax1.set_xlabel('Lap')
ax1.set_ylabel('Time (s)', color='tab:blue')


# Highlight fastest lap
ax1.scatter(fastest_lap, fastest_time, s=100) # - highlight fastest lap
ax1.annotate(
    f'Fastest: {fastest_time}s', (fastest_lap, fastest_time), 
    xytext=(fastest_lap, fastest_time+1), arrowprops=dict(arrowstyle='->') # - annotate fastest lap i.e. add text with arrow
)

# Tyre wear on right y-axis
ax2 = ax1.twinx() # - create second y-axis
ax2.plot(df['lap'], df['tyre_wear'], linestyle='--', marker='x', label='Tyre Wear')
ax2.set_ylabel("Tyre Wear (0 = New, 1 = Worn)")

plt.title("Lap Time vs Tyre Degradation")
plt.grid(True)
plt.show()
