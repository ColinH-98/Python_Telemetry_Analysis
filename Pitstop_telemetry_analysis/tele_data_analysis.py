import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("telemetry_lap_data.csv")

# Calculate rolling average of lap times with a window of 5 laps
df['time_rolling'] = df['time'].rolling(window=5).mean()

# Identify fastest lap
fastest_time = df['time'].min()
fastest_lap = df.loc[df['time'].idxmin(), 'lap']

fig, ax1 = plt.subplots()

# lap time and rolling average
ax1.plot(df['lap'], df['time'], alpha=0.4, label='Lap Time', color='blue') # plot lap time with transparency
ax1.plot(df['lap'], df['time_rolling'], linewidth=2, label='5-Lap Rolling Avg', color='orange') # plot rolling average
ax1.set_xlabel('Lap', fontsize=14)
ax1.set_ylabel('Lap Time (s)', fontsize=14)

# highlight fastest lap
ax1.scatter(fastest_lap, fastest_time, s=100, label='Fastest Lap') 

#tyre wear
#ax2 = ax1.twinx()
#ax2.plot(df['lap'], df['tyre_wear'], linestyle='--', label='Tyre Wear', color='red')
#ax2.set_ylabel('Tyre Wear (0 = New, 1 = Worn)', fontsize=14)

# Adjust tick label sizes i.e. numbers along axis size 
ax1.tick_params(axis='both', labelsize=12)
#ax2.tick_params(axis='y', labelsize=12)

# Put grid on both axes - replaces plt.grid(True)
ax1.grid(True, which='both', axis='both')

# Plot title and font size
plt.title('Telemetry Lap Time and 5-Lap Rolling Average', fontsize=14)
fig.legend(loc='upper center', fontsize=14)
plt.show()