from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class FarmerProfile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE,related_name="farmer_profile")
    farm_name =models.CharField(max_length=256,blank=True,null=True)

    def __str__(self):
        return self.user.username
    

class CustomerProfile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE, related_name='customer_profile')
    address = models.CharField(max_length=256,blank=True,null=True)

    def __str__(self):
        return self.user.username

class Products(models.Model):
    farmer= models.ForeignKey(FarmerProfile,on_delete=models.CASCADE, related_name="products")
    name = models.CharField(max_length=256)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    stock = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.name} - {self.farmer.farm_name}"

class CartItem(models.Model):
    customer = models.ForeignKey(CustomerProfile,on_delete=models.CASCADE, related_name="cart_item")
    product= models.ForeignKey(Products,on_delete=models.CASCADE,related_name="cart_items")
    quantity= models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.customer.user.username