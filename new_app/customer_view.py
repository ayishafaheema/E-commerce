from django.contrib import messages
from django.core.exceptions import ObjectDoesNotExist
from django.shortcuts import render, redirect

from new_app.models import (
    customer,
    Product,
    seller,
    Cart,
    Order,
    OrderItem
)


def customer_base(request):
    return render(request, 'customer/customer_base.html')

def customer_view_product(request):
    product_data = Product.objects.all()
    print("Products:", product_data)
    print("Count:", product_data.count())

    return render(request, "index.html", {"data": product_data})
def add_to_cart(request, product_id):

    try:
        customer_data = customer.objects.get(user=request.user)
        product = Product.objects.get(id=product_id)

        

        if Cart.objects.filter(
            product_data=product,
            customer_data=customer_data
        ).exists():
            messages.info(request, "Product already exists in your cart.")
            return redirect("customer_view_product")


        else:
            obj = Cart()
            obj.product_data = product
            obj.customer_data = customer_data
            obj.save()

    except:

        return redirect("login_view")


    return redirect("customer_view_product")


def view_product(request):
    seller_data = seller.objects.get(user=request.user)
    data = Product.objects.filter(seller_data=seller_data)

    return render(
        request,
        "seller/seller_view_product.html",
        {"data": data}
    )
def view_cart(request):
    customer_data = customer.objects.get(user=request.user)
    data = Cart.objects.filter(customer_data=customer_data)
    total = 0
    item_count=0

    for item in data:
        total += (item.product_data.price*item.product_count)
        item_count+=item.product_count



    # item_count=Cart.product_count.count()

    return render(request, "customer/test_cart.html", {
                                                        "cart_data": data,
                                                       "total": total,
                                                       "item_count": item_count,})

def remove_from_cart(request,id):
    data = Cart.objects.get(id=id)
    data.delete()

    return redirect("view_cart")




def increase_count(request, id):
    data = Cart.objects.get(id=id)
    data.product_count += 1
    data.save()
    return redirect("view_cart")


def decrease_count(request, id):
    data = Cart.objects.get(id=id)
    data.product_count-= 1
    data.save()
    return redirect("view_cart")


def checkout(request):

    customer_data = customer.objects.get(user=request.user)

    cart_items = Cart.objects.filter(customer_data=customer_data)

    total = 0

    for item in cart_items:
        total += item.product_data.price * item.product_count

    product = item.product_data
    if item.product_count >= product.quantity:
        messages.info(request, "product out of stock")

        return redirect("view_cart")
    else:
        if request.method == "POST":

            order = Order()

            order.customer_data = customer_data
            order.full_name = request.POST["full_name"]
            order.address = request.POST["address"]
            order.phone = request.POST["phone"]
            order.total_amount = total
            order.payment_status = "Paid"

            order.save()

            for item in cart_items:
                obj = OrderItem()

                obj.order_data = order
                obj.product_data = item.product_data
                obj.quantity = item.product_count
                obj.price = item.product_data.price

                obj.save()

                product = item.product_data
                if item.product_count >= product.quantity:
                    print("product out of stock")

                print(item.product_count)
                product.quantity = product.quantity - item.product_count
                print(product.quantity)
                product.save()

            cart_items.delete()

            return redirect("order_success")



    return render(request, "customer/checkout.html", {
        "cart_items": cart_items,
        "total": total,
    })

def order_success(request):
    return render(request, "customer/order_success.html")