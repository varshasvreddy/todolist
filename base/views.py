from django.shortcuts import render,redirect
from .models import *

# Create your views here.
def home(request):
    return render (request,'home.html')

def add(request):
    if request.method=='POST':
        title=request.POST.get['title']
        desc=request.POST.get['desc']
        Task.objects.create(
            title=title,
            desc=desc,
    )
    return render(request,'add.html')

def completed(request):
    return render(request,'completed.html')

def trash(request):
    return render(request,'trash.html')

def about(request):
    return render(request,'about.html')



