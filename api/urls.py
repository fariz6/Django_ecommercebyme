from django.urls import path
from . import views
from .views import track_order_api

urlpatterns = [
    path('customers/', views.customers),
    path('track/<int:order_id>/', views.track_order_api, name='track-order'),

   
]
