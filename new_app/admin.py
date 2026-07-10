from django.contrib import admin
from .models import login_data, seller, customer

# Register your models here.

admin.site.register(login_data)
admin.site.register(seller)
admin.site.register(customer)