from django.shortcuts import render 
from django.http import HttpResponse

def home(request):
    return HttpResponse("this my project") 

def demo(request):
    return HttpResponse("this is DemoProject")