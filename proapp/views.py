from django.shortcuts import render, redirect
from django.http import HttpResponse

def projects(request):
    return render(request,'projects.html')

def project(request,i):
    return render (request,'singleProject.html')

def createproject(request):
    return render(request,'form.html')

def edit(request,i):
    return render(request,'')

def delete(request,i):
    return render(request,'delete.html')

def main(request):
    return render(request,'home.html')