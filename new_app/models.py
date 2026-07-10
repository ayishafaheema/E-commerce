from django.contrib.auth.models import AbstractUser
from django.db import models
from django.forms.fields import ChoiceField


# Create your models here.
class login_data(AbstractUser):
    is_seller = models.BooleanField(default=False)
    is_customer = models.BooleanField(default=False)

class seller(models.Model):
    user = models.OneToOneField(login_data, on_delete=models.CASCADE)

    store_name = models.CharField(max_length=100)
    store_description = models.TextField()
    phone = models.IntegerField()
    address = models.TextField()

class customer(models.Model):
    user = models.OneToOneField(login_data, on_delete=models.CASCADE)

    email = models.EmailField()
    phone = models.IntegerField()
    address = models.TextField()


class Product(models.Model):
    seller_data = models.ForeignKey(seller, on_delete=models.CASCADE)

    name = models.CharField(max_length=100)
    price = models.IntegerField()
    quantity = models.IntegerField()
    image = models.FileField(upload_to='image/')
    brand = models.CharField(max_length=100)

    GENDER_CHOICES = (
        ('male', 'Male'),
        ('female', 'Female'),
    )

    category = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )