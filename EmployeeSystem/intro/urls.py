from django.urls import path
from intro import views

urlpatterns = [
    path('welcome/', views.welcome_message, name='welcome'),
    path('message/', views.another_message, name='message'),
    path('innovations/', views.it_innovations, name='innovations'),
    path('languages/' , views.top_programming_languages, name='languages'),
]