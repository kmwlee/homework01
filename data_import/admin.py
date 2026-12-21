from django.contrib import admin
from .models import Booking, Restaurant, Supplier

# Register your models here.

@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'cuisine','address','phone')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('cust_name', 'phone', 'datetime', 'num_persons')

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'leadtime', 'phone')