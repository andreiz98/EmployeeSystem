from django.shortcuts import render
from django.views.generic import CreateView, ListView

from manager.forms import ManagerForm

from manager.models import Manager


# Create your views here.

class ManagerCreateView(CreateView):
    template_name = 'manager/manager.html'
    model = Manager
    form_class = ManagerForm
    success_url = '/create_manager/'

class ManagerListView(ListView):
    template_name = 'manager/list_of_managers.html'
    model = Manager
    context_object_name = 'all_managers'