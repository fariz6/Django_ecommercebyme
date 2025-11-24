from django.db import models

class Customers(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, null=True)
    email = models.EmailField(max_length=254, null=True)

    def __str__(self):
        return self.name
