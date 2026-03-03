from django.db import models

from manager.models import Manager

gender = [
    ('male', 'Male'),
    ('female', 'Female'),
    ('other', 'Other')
]

class Employee(models.Model):

    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(max_length=100)
    age = models.PositiveIntegerField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    hire_date = models.DateField()
    gender = models.CharField(choices=gender, max_length=6)
    manager = models.ForeignKey(Manager, on_delete=models.CASCADE, null=True, blank=True)

    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
