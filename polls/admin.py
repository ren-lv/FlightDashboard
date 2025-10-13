from django.contrib import admin
from .models import Airport, Airline, Flight, Passenger, Ticket 
# Register your models here.

admin.site.register(Airport)
admin.site.register(Airline)
admin.site.register(Flight)
admin.site.register(Passenger)
admin.site.register(Ticket)
