from django.db import models

# Create your models here.

class StudentModel(models.Model):
    
    name = models.CharField(max_length=50)
    email = models.EmailField()
    age = models.PositiveIntegerField()
    department = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
    
