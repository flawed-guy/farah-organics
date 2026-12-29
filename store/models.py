from django.db import models
import datetime

# Create your models here
class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Categories'
class Customer(models.Model):

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=10)
    email = models.EmailField(max_length=100)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(default=0,decimal_places=2,max_digits=6)
    desc = models.CharField(max_length=500)
    image = models.ImageField(upload_to='uploads/product')
    category = models.ForeignKey(Category,on_delete=models.CASCADE, default=1)
    is_sale = models.BooleanField(default=False)
    sale_price = models.DecimalField(default=0,decimal_places=2,max_digits=6)
    
    def __str__(self):
        return f'{self.name} - {self.category}'

class Order(models.Model):
    pass