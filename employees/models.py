from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    designation = models.CharField(max_length=30)
    salary = models.PositiveIntegerField()
    date_joined = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
