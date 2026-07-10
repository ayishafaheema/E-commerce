from django.shortcuts import render

from new_app.models import customer, Product


def customer_base(request):
    return render(request, 'customer/customer_base.html')

def customer_view_product(request):
    product_data = Product.objects.all()
    return render(request, "index.html", {"data": product_data})

