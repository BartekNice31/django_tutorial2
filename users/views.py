from django.shortcuts import render,redirect
from django.http import HttpResponse,HttpResponseNotAllowed
from pathlib import Path
from datetime import datetime
from .USERS import users_list
from . forms import *
from . models import UserModel
# Create your views here.

def get_current_path(request):
    return HttpResponse(f"The project users has been started from path: {Path.cwd()}")

def get_time_now(request):
    return HttpResponse(f"Time now is: {datetime.now()}")

def about(request):
    return HttpResponse(f"This is project about users")

def hello_html_view(request):
    time_now=datetime.now()
    return render(request,'users/hello.html'
                ,{"arg1":time_now})

def hellofromusers(request):
    arg1=datetime.now()
    arg2=Path.cwd()
    return render(request,'users/hellofromusers.html'
                ,{'arg1':arg1
                ,'arg2':arg2})

def getallusers(request):
    return render(request,"users/users_list.html",{"users":users_list})

def redirectallusers(request):
    return redirect('getallusers')

def post_user(request):
    if request.method=="POST":
        user_form=UserForm(request.POST)
        if user_form.is_valid():
            id=user_form.cleaned_data['id']
            login=user_form.cleaned_data['login']
            email=user_form.cleaned_data['email']
            password=user_form.cleaned_data['password']
            return HttpResponse(f"You added new user: id={id}\
                                ,login={login}\
                                ,email={email}\
                                ,password={password}")
        return HttpResponse(f"Błędy formularza: {user_form.errors}")
    else:
        return HttpResponseNotAllowed(['POST'])
    
def submit_user(request):
    return render(request,'users/user_submit.html')

def submit_user_django(request):
    user_form=UserForm()
    return render(request,'users/user_submit_django.html',{"user_form":user_form})

def users_view(request):
    if request.method=="POST":
        user=UserFormModel(request.POST)
        if user.is_valid():
            user_obj=user.save()
            return HttpResponse("User succesfully created!")
    else:
        form=UserFormModel()
        users=UserModel.objects.all()
        return render(request,"users/users.html",{"form":form,"users":users})