import pandas as pd
import matplotlib.pyplot as plt



df = pd.read_csv("laps.csv")
print(df)

fastest_lap_number = df['lap'][df['time'].idxmin()]  # - .idxmin() finds index of smallest time
print(f"The fastest lap number is: {fastest_lap_number}")

fastest_lap_time = df['time'].min() # - .min() finds smallest time
print(f"The fastest lap time is: {fastest_lap_time} seconds")

avg_speed = df['speed'].mean() # - .mean() calculates average speed
print(f"The average speed is: {avg_speed} km/h")

laps_under_72 = df[df['time'] < 72]  # - filters DataFrame to laps under 72 seconds
print("Laps under 72 seconds:", laps_under_72)




# Line plot of lap times
plt.plot(df['lap'], df['time'], marker='o') # - line plot with markers
plt.title('Lap Time per lap')
plt.xlabel('Lap')
plt.ylabel('Time (s)')
plt.grid(True) # - adds grid for better readability
plt.show() # - displays the plot

# Bar chart
plt.bar(df['lap'], df['speed'], color='orange') # - bar chart of speed per lap
plt.title('Speed per lap')
plt.xlabel('Lap')
plt.ylabel('Speed (km/h)')
plt.show() # - displays the plot


# Combining plots 

fig, ax1 = plt.subplots()

# Plot lap time on left axis y-axis
color = 'tab:blue'
ax1.set_xlabel('lap')
ax1.set_ylabel('Time (s)', color=color)
ax1.plot(df['lap'], df['time'], color=color, marker='o')
ax1.tick_params(axis='y', labelcolor=color) # - sets y-axis label color

# Lap time line
ax1.plot(df['lap'], df['time'], marker='o')
ax1.set_xlabel("Lap")
ax1.set_ylabel("Time (s)")

# Highlight fastest lap
ax1.scatter(fastest_lap_number, fastest_lap_time, color='green', s=100, zorder=5, label='Fastest Lap')
ax1.annotate(f'Fastest: {fastest_lap_time}s', 
             xy=(fastest_lap_number, fastest_lap_time),
             xytext=(fastest_lap_number, fastest_lap_time+1),
             arrowprops=dict(facecolor='green', shrink=0.05),
             color='green')

# Highlight laps under 72 seconds 

for lap in df[df['time'] < 72] ['lap']: # iterate over laps under 72 seconds
    ax1.axvspan(lap-0.3, lap+0.3, color='yellow', alpha=0.2) # - highlight with vertical span

# Create a second y-axis for speed
ax2 = ax1.twinx()
color = 'tab:orange'
ax2.set_ylabel('Speed (km/h)', color=color)
ax2.plot(df['lap'], df['speed'], color=color, marker='x')
ax2.tick_params(axis='y', labelcolor=color) # - sets y-axis label color


# Title and grid
plt.title('Lap Time and Speed per lap')
fig.tight_layout() # - adjusts layout to prevent overlap
plt.grid(True) # - adds grid for better readability

plt.show() # - displays the plot