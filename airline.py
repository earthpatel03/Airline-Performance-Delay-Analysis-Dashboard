import pandas as pd
import random
from faker import Faker

fake = Faker()


fake = Faker()

# Data lists
airlines = ["Indigo", "Air India", "SpiceJet", "Vistara", "Akasa Air"]
cities = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Hyderabad", "Kolkata", "Ahmedabad"]

data = []

for i in range(10000):
    source = random.choice(cities)
    destination = random.choice([c for c in cities if c != source])
    
    # Delay logic
    delay = random.choice([0, random.randint(5, 180)])
    
    # Distance & pricing
    distance = random.randint(300, 2500)
    price = distance * random.randint(3, 8)
    
    # Delay Status
    if delay == 0:
        status = "On Time"
    elif delay < 30:
        status = "Minor Delay"
    else:
        status = "Major Delay"

    data.append([
        i + 1,
        random.choice(airlines),
        source,
        destination,
        fake.time(),
        fake.time(),
        delay,
        status,
        distance,
        price,
        fake.date_this_year(),
        fake.date_this_year(),
        random.choice(["Economy", "Business"]),
        random.randint(1, 5)
    ])

# Create DataFrame
df = pd.DataFrame(data, columns=[
    "Flight_ID", "Airline", "Source_City", "Destination_City",
    "Departure_Time", "Arrival_Time", "Delay_Minutes", "Delay_Status",
    "Distance", "Ticket_Price", "Booking_Date",
    "Travel_Date", "Seat_Class", "Passenger_Count"
])

# Save CSV
df.to_csv("airline_data.csv", index=False)

print("✅ Dataset created successfully: airline_data.csv")