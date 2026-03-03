from django.shortcuts import render
from django.views.generic import TemplateView

class HomeTemplateView(TemplateView):
    template_name = 'home/homepage.html'

    def get_context_data(self, **kwargs):
        pass
    
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)