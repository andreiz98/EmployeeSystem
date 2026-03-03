from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render

def welcome_message(request):
    return HttpResponse("<h1>Hello Django!</h1>")


def another_message(request):
    return HttpResponse("<h1>Hello friends!")

@login_required
def it_innovations(request):
    context = {
        'innovations':[
            {
                'name': 'Cloud',
                'impact': 'A revolutionat modul in care se stocheaza datele si se acceseaza'
            },
            {
                'name': 'Blockchain',
                'impact': 'A transformat securitatea digitala si a introdus o noua modalitate de plata'
            },
            {
                'name': 'Machine learning',
                'impact': 'A accelarat automatizarea si analiza datelor'
            }
        ]
    }

    return render(request, 'intro/it_innovation.html', context)

@login_required
def top_programming_languages(request):
    context = {
        'description':[
            {
                'name': 'Python',
                'description': 'A revolutionat modul in care se stocheaza datele si se acceseaza'
            },
            {
                'name': 'Java',
                'description': 'A transformat securitatea digitala si a introdus o noua modalitate de plata'
            }
        ]
    }

    return render(request, 'intro/top_programming_languages.html', context)