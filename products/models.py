from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"


class Product(models.Model):
    category = models.ForeignKey(
        Category, 
        on_delete=models.SET_NULL, 
        null=True, blank=True,
        related_name='products'
    )
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/')
    is_sold_out = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']

class CarouselImage(models.Model):
    image = models.ImageField(upload_to='carousel/')
    caption = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Slide {self.order} — {self.caption or 'no caption'}"

    class Meta:
        ordering = ['order']


class Avis(models.Model):
    STARS = [(i, f'{i} étoiles') for i in range(1, 6)]
    name = models.CharField(max_length=100)
    stars = models.IntegerField(choices=STARS, default=5)
    comment = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} — {self.stars}★"

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Avis clients"


class BestSellerCarousel(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='carousel_slides')
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    caption = models.CharField(max_length=200, blank=True, help_text="Optional text overlay")

    def __str__(self):
        return f"Best Seller: {self.product.name}"

    class Meta:
        ordering = ['order']
        verbose_name = "Best Seller Slide"
        verbose_name_plural = "Best Seller Carousel"

class ProductColor(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='colors')
    color_name = models.CharField(max_length=50)  # e.g., "Rouge", "Bleu", "Noir"
    color_code = models.CharField(max_length=20, blank=True, help_text="Hex code like #FF0000 for visual swatch")
    stock_quantity = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    additional_price = models.DecimalField(max_digits=10, decimal_places=2, default=0, help_text="Extra cost for this color (if any)")

    def __str__(self):
        return f"{self.product.name} - {self.color_name} ({self.stock_quantity} in stock)"

    class Meta:
        verbose_name = "Product Color"
        verbose_name_plural = "Product Colors"
        unique_together = ['product', 'color_name']  # Prevent duplicate colors per product

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='products/')
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.product.name} - image {self.order}"

    class Meta:
        ordering = ['order']