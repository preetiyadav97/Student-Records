from django.db import models

# Create your models here.
class Tabledetail(models.Model):
    name=models.CharField(max_length=300)
    profile=models.CharField(max_length=200)
    phone = models.IntegerField()
    salary=models.IntegerField()
    
    def __str__(self): 
        return self.name 
