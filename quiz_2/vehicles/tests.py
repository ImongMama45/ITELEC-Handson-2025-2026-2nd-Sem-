from django.test import TestCase
from .models import Vehicle, Car, Motorcycle


class VehicleInheritanceTest(TestCase):

    def setUp(self):
        self.car = Car.objects.create(brand="Toyota", price=500000, doors=4)
        self.moto = Motorcycle.objects.create(brand="Honda", price=120000, helmet_included=True)

    def test_vehicle_info_base(self):
        v = Vehicle.objects.create(brand="Generic", price=100000)
        self.assertEqual(v.vehicle_info(), "Generic costs 100000")

    def test_car_vehicle_info(self):
        self.assertEqual(self.car.vehicle_info(), "Toyota Car with 4 doors costs 500000")

    def test_motorcycle_vehicle_info(self):
        self.assertEqual(self.moto.vehicle_info(), "Honda Motorcycle costs 120000")

    def test_inheritance(self):
        self.assertIsInstance(self.car, Vehicle)
        self.assertIsInstance(self.moto, Vehicle)

    def test_polymorphism(self):
        vehicles = [self.car, self.moto]
        results = [v.vehicle_info() for v in vehicles]
        self.assertIn("Toyota Car with 4 doors costs 500000", results)
        self.assertIn("Honda Motorcycle costs 120000", results)
