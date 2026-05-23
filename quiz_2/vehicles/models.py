from django.db import models


# PART 1: Base Model
class Vehicle(models.Model):
    brand = models.CharField(max_length=100)
    price = models.FloatField()

    def vehicle_info(self):
        return f"{self.brand} costs {int(self.price)}"

    def __str__(self):
        return self.vehicle_info()

    class Meta:
        app_label = 'vehicles'


# PART 2: Child Models
class Car(Vehicle):
    doors = models.IntegerField(default=4)

    def vehicle_info(self):
        return f"{self.brand} Car with {self.doors} doors costs {int(self.price)}"

    def __str__(self):
        return self.vehicle_info()

    class Meta:
        app_label = 'vehicles'


class Motorcycle(Vehicle):
    helmet_included = models.BooleanField(default=False)

    def vehicle_info(self):
        return f"{self.brand} Motorcycle costs {int(self.price)}"

    def __str__(self):
        return self.vehicle_info()

    class Meta:
        app_label = 'vehicles'
