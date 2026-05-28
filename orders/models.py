from django.db import models
from products.models import Product

class Order(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ]

    # Client info
    full_name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    wilaya = models.CharField(max_length=100)
    address = models.TextField()
    note = models.TextField(blank=True)

    # Order meta
    status = models.CharField(
        max_length=20, 
        choices=STATUS_CHOICES, 
        default='pending'
    )
    total_price = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        default=0
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Order #{self.id} - {self.full_name} ({self.status})"

    class Meta:
        ordering = ['-created_at']


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order, 
        on_delete=models.CASCADE, 
        related_name='items'
    )
    product = models.ForeignKey(
        Product, 
        on_delete=models.SET_NULL, 
        null=True
    )
    product_name = models.CharField(max_length=200)  # snapshot in case product deleted
    product_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    quantity = models.PositiveIntegerField(default=1)

    def get_total(self):
        if self.product_price is None or self.quantity is None:
            return 0
        return self.product_price * self.quantity

    def __str__(self):
        return f"{self.quantity}x {self.product_name}"