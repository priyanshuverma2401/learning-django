from django.http import HttpResponse
from django.shortcuts import render

def HomePage(request):
  # return HttpResponse("Hello, you are at home page.")
  return render(request, 'website/index.html')

def AboutPage(request):
  # return HttpResponse("Hello, You are at about page.")
  return render(request, 'website/about.html')

def ContactPage(request):
  # return HttpResponse("Hello, You are at contact page.")
  return render(request, 'website/contact.html')

def OurServices(request):
  # return HttpResponse("Hello, you are at OurServices Page.")
  return render(request, 'website/ourservices.html')