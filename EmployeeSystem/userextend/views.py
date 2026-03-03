import random


from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.shortcuts import redirect
from django.views.generic import CreateView
from userextend.forms import UserForm

from userextend.models import Log
from EmployeeSystem.settings import EMAIL_HOST_USER

from datetime import datetime


class UserCreateView(CreateView):
    template_name = 'userextend/create_user.html'
    model = User
    form_class = UserForm
    success_url = '/login/'

    def form_valid(self, form):
        if form.is_valid():
            user = form.save(commit=False)

            user.first_name = user.first_name.title()
            user.last_name = user.last_name.title()

            username = f'{user.first_name[0].lower()}{user.last_name.lower().replace(" ","")}_{str(random.randint(100000,999999))}'
            user.username = username

            msg = f'Welcome {username}!'
            Log.objects.create(text=msg, created_at=datetime.now(), updated_at=datetime.now())

            subject = f'Welcome {username}!'
            message = f'Hi {username}!'

            send_mail(subject, message, EMAIL_HOST_USER, [user.email])

            user.save()

        return redirect("login")
