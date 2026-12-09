from .models import Restaurant
from django  import forms 
class RestaurantForm(forms.ModelForm):
    class Meta:
        model=Restaurant
        fields = ['restaurant_name','restaurant_location','dish_item']