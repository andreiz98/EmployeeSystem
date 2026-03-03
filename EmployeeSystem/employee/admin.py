from django.contrib import admin

from employee.models import Employee

from manager.models import Manager

# Register your models here.

admin.site.register(Employee)
admin.site.register(Manager)
