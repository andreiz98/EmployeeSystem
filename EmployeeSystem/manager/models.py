from django.db import models

department_choices = [
    ('HR', 'HR'),
    ('IT', 'IT'),
    ('Sales', 'Sales'),
    ('Marketing', 'Marketing'),
    ('Finance', 'Finance'),
]

class Manager(models.Model):

    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(max_length=100)
    department = models.CharField(choices=department_choices, max_length=30)
    hire_date = models.DateField()

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
