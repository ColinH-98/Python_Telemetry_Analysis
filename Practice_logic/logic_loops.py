lap_time = 73.5


if lap_time < 72:
    print("Lap time is within the target!")
elif lap_time < 74:
    print("Avergae lap")
else:
    print("Slow Lap")
    
lap_times = [71.5, 71.7, 71, 72.3, 73.0, 74.5, 75.2]


print(lap_times)
print(lap_times[0])
print(lap_times[-1])

for lap in lap_times:
    print(lap )

for lap in lap_times:
    if lap < 72:
        print("Fast lap:", lap)
    elif lap < 74:
        print("Average lap:", lap)
    else:
        print("Slow lap:", lap)


#Create a script that:
#Loops through lap times
#Counts how many are under 72s
#Prints the result

#Counting so i must initialize a counter
fast_count = 0 

for lap in lap_times:
    if lap < 72:
        fast_count += 1  #Increment the counter

print("Number of fast laps:", fast_count)