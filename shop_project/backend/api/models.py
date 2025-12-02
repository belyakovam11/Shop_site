from django.db import models
from django.contrib.auth.models import AbstractUser


# ---------------------------------------------------------
# Пользовательская модель пользователя
# ---------------------------------------------------------
class User(AbstractUser):
    rating = models.IntegerField(default=0)

    def __str__(self):
        return self.username


# ---------------------------------------------------------
# Категория товаров
# ---------------------------------------------------------
class Category(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


# ---------------------------------------------------------
# Товар
# ---------------------------------------------------------
class Product(models.Model):
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name="products"
    )
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to="products/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# ---------------------------------------------------------
# Заказ
# ---------------------------------------------------------
class Order(models.Model):
    STATUS_CHOICES = [
        ("NEW", "Новый"),
        ("PROCESSING", "В обработке"),
        ("SHIPPED", "Отправлен"),
        ("DELIVERED", "Доставлен"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="NEW")

    def __str__(self):
        return f"Order #{self.id} — {self.user.username}"


# ---------------------------------------------------------
# Позиция заказа
# ---------------------------------------------------------
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"


# ---------------------------------------------------------
# Избранные товары
# ---------------------------------------------------------
class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="favorites")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="favorited_by")

    class Meta:
        unique_together = ("user", "product")

    def __str__(self):
        return f"{self.user.username} -> {self.product.name}"
