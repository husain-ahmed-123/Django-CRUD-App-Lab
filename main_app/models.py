from django.db import models

class Restaurant(models.Model):
    restaurant_name = models.CharField(max_length=80,null=True)
    restaurant_location = models.CharField(max_length=80,null=True)
    dish_item = models.CharField(max_length=80,null=True)
    def __str__(self):
        return f'{self.restaurant_name}{self.restaurant_location}{self.dish_item}'
    class Meta:
        db_table='restaurant'
    
