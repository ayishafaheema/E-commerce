from django.shortcuts import render, redirect

from new_app.forms import sellerForm, customerForm, productForm
from new_app.models import seller, customer, login_data, Product


def admin_base(request):
    return render(request, 'admin/admin_base.html')

def view_sellers(request):
    data=seller.objects.all()
    print(data)
    return render(request,"admin/seller_view.html",{"data":data})



def seller_delete(request, id):
    data = seller.objects.get(id=id)
    data.delete()
    return redirect("seller_table")


def seller_update(request, id):
    data = seller.objects.get(id=id)
    form = sellerForm(instance=data)
    if request.method == "POST":
        form1 = sellerForm(request.POST, instance=data)
        if form1.is_valid():
            form1.save()
            return redirect("seller_table")

    return render(request, "seller_registration.html", {"form3": form})


def view_customers(request):
    data=customer.objects.all()
    print(data)
    return render(request,"admin/customer_view.html",{"data":data})

def customer_delete(request, id):
    data = customer.objects.get(id=id)
    data.delete()
    return redirect("customer_table")



def view_product(request):
    data = Product.objects.all()
    return render(request, "admin/view_product.html", {"data": data})


