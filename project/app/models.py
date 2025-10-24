from django.db import models

# Create your models here.

from django.db import models
from django.contrib.auth.models import User


class Restaurant(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    address = models.TextField()
    phone = models.CharField(max_length=13)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Menu(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='menus')
    title = models.CharField(max_length=255)
    description = models.TextField()

    def __str__(self):
        return self.title


class Dish(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='dishes', null=True, blank=True)
    menu = models.ForeignKey(Menu, on_delete=models.CASCADE, related_name='dishes', null=True, blank=True)
    name = models.CharField(max_length=255)
    price = models.BigIntegerField()

    def __str__(self):
        return self.name


class Customer(models.Model):
    username = models.CharField(max_length=255)
    phone = models.CharField(max_length=13)
    address = models.TextField()

    def __str__(self):
        return self.username


class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='orders')
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='orders')
    currency = models.CharField(max_length=10)

    def __str__(self):
        return f"Order {self.id} - {self.customer.username}"



class Driver(models.Model):
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=13)

    def __str__(self):
        return self.name


class Like(models.Model):
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    like = models.BooleanField()  # True = like, False = dislike

    def __str__(self):
        return f"{self.user} → {self.dish} ({'Like' if self.like else 'Dislike'})"



class Comment(models.Model):
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}: {self.text[:30]}"