from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect

from new_app.forms import sellerForm, loginForm, customerForm, productForm


# Create your views here.

def dashboard(request):
    return render(request, 'dashboard.html')



def seller_registration(request):
    register_form=loginForm()
    user_form=sellerForm()
    print("1")
    if request.method=="POST":
        print("2")
        register_form1=loginForm(request.POST)
        user_form1=sellerForm(request.POST)

        if register_form1.is_valid() and user_form1.is_valid():
            print("3")
            user1=register_form1.save(commit=False)
            user1.is_seller=True
            user1.save()
            print("4")
            c=user_form1.save(commit=False)
            c.user=user1
            c.save()
            print("5")
            return redirect('login_view')

    return render(request, 'seller_registration.html',{"form": register_form,"form1":user_form})


def customer_registration(request):
    register_form=loginForm()
    user_form=customerForm()
    if request.method=="POST":
        register_form1=loginForm(request.POST)
        user_form1=customerForm(request.POST)
        if register_form1.is_valid() and user_form1.is_valid():
            user1=register_form1.save(commit=False)
            user1.is_customer=True
            user1.save()
            c=user_form1.save(commit=False)
            c.user=user1
            c.save()
            return redirect('login_view')
    return render(request, 'customer_registration.html',{"form": register_form,"form1":user_form})


def Login(request):

    if request.method == "POST":

        username = request.POST.get('uname')
        password = request.POST.get('psw')

        print("USERNAME:", username)
        print("PASSWORD:", password)

        user = authenticate(username=username, password=password)

        print("USER:", user)

        if user is not None:

            print("LOGIN SUCCESS")

            login(request, user)

            print("is_seller:", user.is_seller)
            print("is_customer:", user.is_customer)
            print("is_staff:", user.is_staff)

            if user.is_seller:
                return redirect('seller_view')

            elif user.is_customer:
                return redirect('customer_view_product')

            elif user.is_staff:
                return redirect('admin_view')

        else:
            print("INVALID USERNAME OR PASSWORD")

    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect("customer_view_product")

