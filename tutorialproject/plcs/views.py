from django.shortcuts import render,redirect
from django.http import HttpRequest,HttpResponse,HttpResponseNotAllowed
from datetime import datetime
from pathlib import Path 
from . MACHINES import machines

def list_of_machines(request): 
    return render(request,"plcs/list_of_machines.html",{"machines":machines})

def list_of_devices_leak_tester(request):
    pass