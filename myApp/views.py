from django.http import HttpResponse
from django.shortcuts import render
from services.models import Service

def home(request):
    services_details=Service.objects.all()
    data={
        'services_details':services_details
        }
    
    return render(request,'index.html',data)


def about(request):
    return render(request,'about.html')

def details(request, id):
    return HttpResponse(id)

def contact(request):
    return render(request ,"contact.html")

def login(request):
    return render(request,"login.html")
def register(request):
    return render(request,"register.html")

def services(request):

    services_data=Service.objects.all().order_by('service_title')
    data ={
        'servicesData': services_data
        }
    return render(request,"course.html",data)

def service_details(request,serviceid):
    serviceDetails = Service.objects.get(id=serviceid)
    data={
        'serviceDetails':serviceDetails
        }
    return render(request,"service_details.html",data)
