from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    path('',views.homepage),
    path('restaurant/<int:id>/', views.restaurant_details),
    path('restaurant/create/',views.restaurant_create),
    path('restaurant/<int:id>/edit',views.update_restaurant),
    path('restaurant/<int:id>/delete',views.delete_restaurant)
]
