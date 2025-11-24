from django.db import models

# Create your models here.
class Customer(models.Model):
    name = models.CharField(max_length=100, null=True)
    phone = models.CharField(max_length=15, null=True)
    email = models.EmailField(max_length=254, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Tag(models.Model):
    name = models.CharField(max_length=50, null=True)
    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=100, null=True)
    
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    description = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    tags = models.ManyToManyField(Tag)


    def __str__(self):
        return self.name
    

    
class Order(models.Model):
    STATUS = [
        ('Pending', 'Pending'),
        ('Out for delivery', 'Out for delivery'),
        ('Delivered', 'Delivered'),
    ]

    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True)
    quantity = models.IntegerField(null=True)
    status = models.CharField(max_length=50, choices=STATUS, null=True)
    courier = models.CharField(max_length=50, default="Shiprocket")
    status = models.CharField(max_length=100, default="Pending")
    awb_number = models.CharField(max_length=10, default="")  # Tracking number
    last_location = models.CharField(max_length=100, blank=True)
    expected_delivery = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"Order {self.id}"

    order_date = models.DateTimeField(auto_now_add=True)
    
