from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class Category(models.Model):
    category_name = models.CharField(max_length=30, unique=True)


class Product(models.Model):
    product_name = models.CharField(max_length=100)
    price = models.PositiveIntegerField()
    phone_number = PhoneNumberField()
    description = models.TextField()
    product_type = models.BooleanField()
    created_date = models.DateField(auto_now_add=True)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
