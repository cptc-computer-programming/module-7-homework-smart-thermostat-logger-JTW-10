MIN_VALID_TEMP = 40
MAX_VALID_TEMP = 100

COLD_LIMIT = 68
WARM_LIMIT = 76

user_readings = int(input("Enter the number of temperature readings: "))
while user_readings <= 0:
    print (f"{user_readings} is an invalid input. The number must be above 0.")
    user_readings = int(input("Enter the number of temperature readings: "))

above_comfort = 0
below_comfort = 0
total = 0

for i in range(user_readings):
    temp_reading = float(input(f"Enter temperature reading {i + 1}: "))
    while temp_reading < MIN_VALID_TEMP or temp_reading > MAX_VALID_TEMP:
        print("Temperature cannot be above 100 or below 40.")
        temp_reading = float(input(f"Enter temperature reading {i + 1}: "))

    total += temp_reading

    if temp_reading < COLD_LIMIT:
        below_comfort += 1
    elif temp_reading > WARM_LIMIT:
        above_comfort += 1

average_temp = total / user_readings

print(f"\nSmart Thermostat Summary")
print(f"------------------------")
print(f"Average Temperature: {average_temp:.1f}")
print(f"Readings Below Comfort Range: {below_comfort}")
print(f"Readings Above Comfort Range: {above_comfort}")