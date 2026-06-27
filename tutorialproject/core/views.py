from django.shortcuts import render
from django.http import HttpRequest,HttpResponse
from datetime import datetime
from pathlib import Path
# Create your views here.

def home(request):
    return HttpResponse(request,f"HOME PAGE") 