from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.home, name='hello'),
    path('hi/', views.hello, name='hello_page'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('customers/<str:pk_test>/', views.customers, name='customers'),
    path('products/', views.user_products, name='user_products'),
    path('create_order/', views.createOrder, name='create_order'),
    path('delete_product/<str:pk>/', views.deleteProduct, name='delete_product'),
    path('create_product/', views.createProduct, name='create_product'),
    path('edit_product/<str:pk>/', views.editProduct, name='edit_product'),
]