from django.db import models

# Create your models here.


class ProductModel(models.Model):

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    stock = models.PositiveIntegerField()
    description = models.TextField()
    is_available = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name
    
    
