
from django.contrib import admin
from django.urls import path,include
from . import views
from rest_framework import routers
from .views import UnitViewSet, HouseViewSet, HouseMemberViewSet

router = routers.DefaultRouter()
router.register(r'units', UnitViewSet)
router.register(r'houses', HouseViewSet)
router.register(r'members', HouseMemberViewSet) 

urlpatterns = [
    path('', include(router.urls)),
    path('admin/get-houses/', views.get_houses, name='get_houses'),
    path("admin/get-house-details/", views.get_house_details, name="get_house_details"),
    ]
