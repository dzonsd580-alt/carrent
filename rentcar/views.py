from django.shortcuts import render,redirect,get_object_or_404
from .models import Car, Costumer
# Create your views here.


def all(request):
    cos=Costumer.objects.all()
    return render(request, 'all.html', {'cos':cos})


def add_costumer(request):
    car=Car.objects.all()
    if request.method=="POST":
        Costumer.objects.create(
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            days=request.POST.get('days'),
            car_id=request.POST.get('car_id'),
            photo=request.FILES.get('photo')
    )  
        return redirect('home')
    return render(request, 'add.html',{'car':car})

def update_info(request, pk):
    customer=get_object_or_404(Costumer,pk=pk)
    car=Car.objects.all()
    if request.method=='POST':
        customer.first_name=request.POST.get('first_name')
        customer.last_name=request.POST.get('last_name')
        customer.days=request.POST.get('days')
        customer.car_id=request.POST.get('car_id')
        if request.FILES.get('photo'):
            customer.photo=request.FILES.get('photo')
        customer.save()
        return redirect('home')
    return render(request, 'update.html', {'car':car, 'customer':customer})


def delete_info(request, pk):
    customer=get_object_or_404(Costumer,pk=pk)
    if request.method=='POST':
        customer.delete()
        return redirect('home')
    return render(request,'delete.html',{'customer':customer})
    

def garage(request):
    car=Car.objects.all()
    return render(request, 'garage.html', {'cars':car})

def add_to_garage(request):
    if request.method=='POST':
        Car.objects.create(
        name=request.POST.get('name')
        )
        return redirect('cars')
    return render(request,'add_to_gg.html')


def delete_car(request,pk):
    cars=get_object_or_404(Car,pk=pk)
    if request.method=="POST":
        cars.delete()
        return redirect('cars')
    return render(request,'deletecar.html',{'car':cars})

    