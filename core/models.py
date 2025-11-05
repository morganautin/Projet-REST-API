from django.db import models

# Create your models here.

class Product(models.Model):
    name = models.CharField(max_length=120)  # ✅ correction ici : max_length au lieu de max-lenght
    price = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=120, unique=True)
    description = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
