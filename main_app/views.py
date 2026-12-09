from django.http import HttpResponse
from django.shortcuts import render ,redirect
from .models import Restaurant
from .forms import RestaurantForm



def homepage(request):
    return render(request,'homepage.html')

def restaurant_details(request,id):
    restaurant = Restaurant.objects.get(id=id)
    return render(request,'restaurant_details.html',{'restaurant':restaurant})

def restaurant_create(request):
    if request.method == 'POST':
        form = RestaurantForm(request.POST)
        if form.is_valid():
            restaurant = form.save()
            return redirect('/restaurant')
    form = RestaurantForm()
    return render(request,'restaurant_form.html',{'form':form})

def update_restaurant(request):
    restaurant = Restaurant.objects.get(id=id)
    form = RestaurantForm(request.POST,instance = restaurant)
    if request.method == 'POST':
        form = RestaurantForm(request.POST)
        if form.is_valid():
            restaurant = form.save()
            return redirect('/restaurant')
    form = RestaurantForm(isinstance=restaurant)
    return render(request,'restaurant_form.html',{'form':form})

def delete_restaurant(request, id):
    restaurant = Restaurant.objects.get(id = id)
    restaurant.delete()
    return redirect('/restaurant')