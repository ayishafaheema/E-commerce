from django.shortcuts import render, redirect
from new_app.models import seller, customer, login_data, Product
from new_app.forms import sellerForm, customerForm, productForm


def seller_base(request):
    return render(request, 'seller/seller_base.html')

def add_product(request):
    login_user = request.user
    seller_data = seller.objects.get(user=login_user)

    if request.method == "POST":
        form = productForm(request.POST, request.FILES)

        if form.is_valid():
            product = form.save(commit=False)
            product.seller_data = seller_data
            product.save()

            return redirect('seller_table')
    else:
        form = productForm()

    return render(request, "seller/add_product.html", {"form": form})


def view_product(request):
    login_user=request.user
    seller_data=seller.objects.get(user=login_user)

    data = Product.objects.filter(seller_data=seller_data)

    print(data)


    return render(request, "seller/seller_view_product.html", {"data": data})

def delete_product(request, id):
    data = Product.objects.get(id=id)
    data.delete()
    return redirect("seller_view_product")


def update_product(request, id):
    data = Product.objects.get(id=id)

    if request.method == "POST":
        form = productForm(request.POST, request.FILES, instance=data)
        if form.is_valid():
            form.save()
            return redirect("seller_view_product")
    else:
        form = productForm(instance=data)

    return render(request, "seller/update_product.html", {"form3": form})


