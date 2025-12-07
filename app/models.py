from django.db import models

# Create your models here.
class Table(models.Model):
    roll=models.PositiveIntegerField()
    name=models.CharField(max_length=300)
    sub=models.CharField(max_length=200)
    marks = models.IntegerField()
    
    
    def __str__(self): 
        return self.name 
    