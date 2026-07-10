from django.urls import path

from new_app import views, admin_view, customer_view, seller_view

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard', views.dashboard, name='dashboard'),
    path('login_view', views.Login, name='login_view'),
    path('seller_register',views.seller_registration,name='seller_register'),
    path('customer_register', views.customer_registration, name='customer_register'),


    # admin
    path('admin_view',admin_view.admin_base, name='admin_view'),
    path('seller_table',admin_view.view_sellers,name='seller_table'),
    path("seller_delete/<int:id>", admin_view.seller_delete, name="seller_delete"),
    path("seller_update/<int:id>", admin_view.seller_update, name="seller_update"),
    path('customer_table',admin_view.view_customers,name='customer_table'),
    path("customer_delete/<int:id>", admin_view.customer_delete, name="customer_delete"),
    path('add_product/', seller_view.add_product, name='add_product'),
    path("view_product/", admin_view.view_product, name="view_product"),


    # customer
    path('customer_view',customer_view.customer_base, name='customer_view'),
    path('customer_view_product',customer_view.customer_view_product,name='customer_view_product'),




    # seller
    path('seller_view',seller_view.seller_base, name='seller_view'),
    path('add_product/', seller_view.add_product, name='add_product'),
    path('delete_product/<int:id>',seller_view.delete_product,name="delete_product"),
    path("update_product/<int:id>", seller_view.update_product, name="update_product"),
    path('seller_view_product/',seller_view.view_product,name="seller_view_product"),
]