from django.contrib.auth.forms import UserCreationForm
from django import forms
from new_app import models
from new_app.models import login_data, customer, seller, Product


class loginForm(UserCreationForm):
    username = forms.CharField()
    password1 = forms.CharField(label="password", widget=forms.PasswordInput)
    password2 = forms.CharField(label="confirm password", widget=forms.PasswordInput)
    class Meta:
        model=login_data
        fields =("username","password1","password2",)

class customerForm(forms.ModelForm):
    class Meta:
        model=customer
        fields = '__all__'
        exclude = ('user',)

class sellerForm(forms.ModelForm):
    class Meta:
        model=seller
        fields = '__all__'
        exclude = ('user',)

class productForm(forms.ModelForm):
    class Meta:
        model=Product
        fields = '__all__'
        exclude=('seller_data',)
