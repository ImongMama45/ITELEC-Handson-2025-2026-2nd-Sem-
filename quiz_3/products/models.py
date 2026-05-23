from django.db import models


class Product(models.Model):
    name  = models.CharField(max_length=200)
    price = models.FloatField()

    def product_info(self):
        return f"{self.name} costs {int(self.price)}"

    def __str__(self):
        return self.product_info()

    class Meta:
        app_label = 'products'
