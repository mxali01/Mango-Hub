from django.db import models

class Order(models.Model):

    name = models.CharField(max_length=100)

    phone = models.CharField(max_length=20)

    order_type = models.CharField(max_length=50)

    address = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name