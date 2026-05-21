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
