from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import *
# Create your views here.
def addemploy(request):
    if request.method=='POST':
      name=request.POST['name']
      age= request.POST['age']
      email=request.POST['email']
      phone=request.POST['phone']
      department=request.POST['department']
      salary=request.POST['salary']
      experience=request.POST['experience']
      data=Employees.objects.create(name=name,age=age,email=email,phone=phone,department=department,salary=salary,experience=experience)
      data.save()
      print('Employs Successfully Registerd')
      return redirect(index)
    return render(request,'add employ details.html')
  
  
def index(request):
   stds= Employees.objects.all()
   experiences = []
   for i in stds:
      if i.experience not in experiences:
         experiences.append(i.experience)
   if request.method=='POST':
      experience= request.POST['experience']
      stds= Employees.objects.filter(experience=experience)    
   return render(request,'index.html',{'stds':stds, 'experiences':experiences})

def update(request,pk):
   stds=Employees.objects.get(pk=pk)
   if request.method=='POST':
      name=request.POST['name']
      email=request.POST['email']
      age= request.POST['age']
      phone=request.POST['phone']
      department=request.POST['department']
      salary=request.POST['salary']
      experience=request.POST['experience']
      Employees.objects.filter(pk=pk).update(name=name,email=email,age=age,phone=phone,department=department,salary=salary,experience=experience)
      return redirect(index)
   return render(request,'update.html',{'stds':stds})
 
 
def delete(request,pk):
  Employees.objects.get(pk=pk).delete()
  return redirect(index)