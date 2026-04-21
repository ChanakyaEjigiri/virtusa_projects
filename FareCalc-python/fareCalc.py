rates = {
    "economy": 10,
    "premium": 18,
    "suv": 25
}

def calculate_fare(distance, vehicle_type, hour):
    vehicle_type = vehicle_type.lower()

    if vehicle_type not in rates:
        return None, None

    base_fare = distance * rates[vehicle_type]
    surge_applied = False

  
    if 17 <= hour <= 20:
        base_fare *= 1.5
        surge_applied = True

    return base_fare, surge_applied



print("\n Welcome to CityCab!")
print("Let's estimate your ride cost quickly.\n")

try:
    distance = float(input("How many kilometers will you travel? "))
    #distance=10
    vehicle = input("Choose your ride (Economy / Premium / SUV): ")
    hour = int(input("What time are you booking? (0–23): "))

    fare, surge = calculate_fare(distance, vehicle, hour)

    if fare is None:
        print("\nSorry, we don't have that vehicle type right now.")
    else:
        print("\nHere's your ride estimate:\n")
        print("--------- RECEIPT ---------")
        print(f"Distance : {distance} km")
        print(f"Vehicle : {vehicle.title()}")
        print(f"Booking Time : {hour}:00 hrs")

        if surge:
            print("Peak Time : Yes (Surge Pricing Applied)")
        else:
            print("Peak Time : No")

        print(f"Total Fare : ₹{fare:.2f}")
        print("-------------------------------")
        print("\nThank you for choosing CityCab!\n")

except ValueError:
    print("\nInvalid inputs... Please enter valid numbers for distance and time.")