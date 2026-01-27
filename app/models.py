from django.db import models

# Create your models here.
class Employees(models.Model):
    name=models.TextField()
    age=models.IntegerField()
    email=models.EmailField()
    phone=models.IntegerField()
    department=models.TextField()
    salary=models.TextField()
    experience=models.TextField()