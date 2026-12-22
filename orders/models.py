from django.db import models
from products.models import Product

class Order(models.Model):
    first_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    is_apid = models.BooleanField(default=False)

    def __str__(self):
        return self.id

    def get_total(self): return sum(i.get_cost() for i in self.items.all())

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)

    price = models.DecimalField(max_digits=10, decimal_places=2)
    qty = models.PositiveIntegerField(default=1)

    def get_cost(self):
        return self.price * self.qty 
