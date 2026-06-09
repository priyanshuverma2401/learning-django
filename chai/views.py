from django.shortcuts import render
from .models import chai_variety
from django.shortcuts import get_object_or_404
# Create your views here.
def all_chai(request):
  chais = chai_variety.objects.all()
  # print(chais)
  # for chai in chais:
  #   print(chai.id)
  return render(request, 'chai/all_chai.html', {'chais': chais})

def masalachai(request):
  return render(request, 'chai/masalachai.html')

def greenTea(request):
  return render(request, 'chai/greentea.html')

def chai_details(request, chai_id):
  chais = get_object_or_404(chai_variety, id=chai_id)
  return render(request, 'chai/chai_details.html', {'chais': chais})
