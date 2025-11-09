from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class Category(models.Model):
    category_name = models.CharField(unique=True, max_length=100)


    def __str__(self):
        return self. category_name


# models.py - добавьте поле category в Product
class Product(models.Model):
    product_name = models.CharField(max_length=100)
    price = models.PositiveSmallIntegerField()
    description = models.TextField()
    product_type = models.BooleanField()
    created_date = models.DateField(auto_now_add=True)
    phone_number = PhoneNumberField()
    image = models.ImageField(null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)  # ДОБАВЬТЕ ЭТУ СТРОКУ

    def __str__(self):
        return self.product_name


