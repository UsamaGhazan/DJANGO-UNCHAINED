from django.shortcuts import render
from django.http import HttpResponse

def say_hello(request,**kwargs):
    isAvailable=kwargs.get('is_available')
    x=1
    y=2
    return HttpResponse(f'{isAvailable} Hello World')

def playGroundHome(request):
    return HttpResponse('Playground Home')