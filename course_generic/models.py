from django.db import models

# Create your models here.
class CourseModel(models.Model):
    title = models.CharField(max_length=100)
    instructor = models.CharField(max_length=50)
    duration = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=7,decimal_places=2)
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.title
    
