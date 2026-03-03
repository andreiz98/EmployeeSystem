from django.urls import path

from userextend import views


urlpatterns = [
    path('register/', views.UserCreateView.as_view(), name='register'),
]