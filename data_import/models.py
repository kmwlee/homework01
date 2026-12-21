from django.db import models

# Create your models here.

class Restaurant(models.Model):
    name = models.CharField(max_length=100, unique=True)
    cuisine = models.CharField(max_length=100,  blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    phone = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.name

class Booking(models.Model):
    cust_name = models.CharField(max_length=50, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    datetime = models.CharField(max_length=50, blank=True, null=True)
    num_persons = models.IntegerField()

    def __str__(self):
        return self.cust_name

class Supplier(models.Model):
    name = models.CharField(max_length=100, unique=True, blank=True, null=True)
    category = models.CharField(max_length=100, blank=True, null=True)
    leadtime = models.CharField(max_length=100, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.name