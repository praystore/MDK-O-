from django.contrib import admin
from .models import Client, Car, Service, Order, OrderItem

admin.site.register(Client)
admin.site.register(Car)
admin.site.register(Service)
admin.site.register(Order)
admin.site.register(OrderItem)