from datetime import datetime

from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.views.generic import CreateView, ListView, UpdateView, DeleteView, DetailView

from employee.models import Employee

from employee.forms import EmployeeForm , EmployeeUpdateForm


class EmployeeCreateView(LoginRequiredMixin, CreateView):
    template_name = 'employee/create_employee.html'
    model = Employee
    form_class = EmployeeForm
    success_url = '/create_employee/'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        now = datetime.now()

        context['current_time'] = now

        context['employee_list'] = Employee.objects.all()

        return context

class EmployeeListView(LoginRequiredMixin, ListView):
    template_name = 'employee/list_of_employee.html'
    model = Employee
    context_object_name = 'all_employee'

    def get_queryset(self):
        return Employee.objects.filter(active=True)

class EmployeeUpdateView(LoginRequiredMixin, UpdateView):
    template_name = 'employee/update_employee.html'
    model = Employee
    form_class = EmployeeUpdateForm
    success_url = '/list_employees/'

class EmployeeDeleteView(LoginRequiredMixin, DeleteView):
    template_name = 'employee/delete_employee.html'
    model = Employee
    success_url = '/list_employees/'

# DetailView este o clasa dezvoltata de Django cu scopul de a afisa informatiile unui obiect

class EmployeeDetailView(LoginRequiredMixin, DetailView):
    template_name = 'employee/details_employee.html'
    model = Employee