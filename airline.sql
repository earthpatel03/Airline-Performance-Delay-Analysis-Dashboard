CREATE DATABASE airline;

USE airline;

CREATE TABLE flights (
    Flight_ID INT,
    Airline VARCHAR(50),
    Source_City VARCHAR(50),
    Destination_City VARCHAR(50),
    Departure_Time TIME,
    Arrival_Time TIME,
    Delay_Minutes INT,
    Distance INT,
    Ticket_Price FLOAT,
    Booking_Date DATE,
    Travel_Date DATE,
    Seat_Class VARCHAR(20),
    Passenger_Count INT
);

SELECT Airline, AVG(Delay_Minutes) AS Avg_Delay
FROM flights
GROUP BY Airline
ORDER BY Avg_Delay DESC;

SELECT HOUR(Departure_Time) AS Hour, AVG(Delay_Minutes)
FROM flights
GROUP BY Hour
ORDER BY Hour;

SELECT Airline, SUM(Ticket_Price * Passenger_Count) AS Revenue
FROM flights
GROUP BY Airline;