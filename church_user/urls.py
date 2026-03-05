
from django.contrib import admin
from django.urls import path,include
from . import views


urlpatterns = [
    path('',views.home,name="home"),
    path('create-order/', views.create_order, name='create_order'),
    path('order-success/', views.order_success, name='order_success'),
    ]
