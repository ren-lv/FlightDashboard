from django.db import models

# Create your models here.
class Airport(models.Model):
    code = models.CharField(max_length=5, unique=True)  #RIX
    name = models.CharField(max_length=200) 
    city = models.CharField(max_length=100) 
    country = models.CharField(max_length=100) 

    def __str__(self):
        return f"{self.code} - {self.city}"

class Route(models.Model):
    departure_airport = models.ForeignKey(Airport, related_name="departures", on_delete=models.CASCADE)
    arrival_airport = models.ForeignKey(Airport, related_name="arrivals", on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.departure_airport} - {self.arrival_airport}"
    
class Pilot(models.Model):
    name = models.CharField(max_length=200)
    surname = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.name} {self.surname}"

    
class Airline(models.Model):
    name = models.CharField(max_length=200)
    iata_code = models.CharField(max_length=3, unique=True)  
    country = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} ({self.iata_code})"

class Flight(models.Model):
    flight_number = models.CharField(max_length=10)  
    airline = models.ForeignKey(Airline, on_delete=models.CASCADE, related_name="flights")
    departure_airport = models.ForeignKey(Airport, related_name="departures", on_delete=models.CASCADE)
    arrival_airport = models.ForeignKey(Airport, related_name="arrivals", on_delete=models.CASCADE)
    departure_time = models.DateTimeField()
    arrival_time = models.DateTimeField()

    def __str__(self):
        return f"{self.flight_number} ({self.departure_airport} → {self.arrival_airport})"

class Passenger(models.Model):
    firtsname = models.CharField(max_length=50)
    lastname = models.CharField(max_length=50)
    passport_number = models.CharField(max_length=20, unique=True)
    flights = models.ManyToManyField(Flight, through="Ticket")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
class Ticket(models.Model):
    passenger = models.ForeignKey(Passenger, on_delete=models.CASCADE)
    flight = models.ForeignKey(Flight, on_delete=models.CASCADE)
    seat = models.CharField(max_length=5)
    booked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ticket {self.seat} for {self.passenger} on {self.flight}"
