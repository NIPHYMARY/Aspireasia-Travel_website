from django.shortcuts import render

def index(request):
    return render(request,'index.html')
def about(request):
    return render(request,'about.html')
def services(request):
    return render(request,'services.html')
def destination(request):
    return render(request,'destination.html')
def wedding(request):
    return render(request,'wedding.html')
def contact(request):
    return render(request,'contact.html')


