from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def students(request):
    students = {'id':1,'name':'Vignay','class':'CSE'}
    return HttpResponse("Hello World")