from django.shortcuts import render

# Create your views here.
def all_chai(request):
  return render(request, 'chai/all_chai.html')

def masalachai(request):
  return render(request, 'chai/masalachai.html')

def greenTea(request):
  return render(request, 'chai/greentea.html')