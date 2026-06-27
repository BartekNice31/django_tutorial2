from django.shortcuts import render,redirect
from django.http import HttpRequest,HttpResponse,HttpResponseNotAllowed
from datetime import datetime
from pathlib import Path
from . forms import PersonForm,TodoForm
from . models import Todo,Person
# Create your views here.

def get_time_now(request):
    return HttpResponse(request,f"Today is {datetime.now()}")

def get_current_path(request):
    return HttpResponse(request,f"Project has been started from {Path.cwd()}")

def hello_world_view(request):
    return HttpResponse(request,"Hello World")

def hello_python(request):
    return HttpResponse(request,"Hello python")

def hello_html_view(request):
    return render(request,'todos/hello.html')

def hello_path(request,name):
    return HttpResponse(request,f"Hello,{name}")

def hello_full_name(request,firstname,lastname,age):
    return HttpResponse(f"Hello, {firstname} {lastname}, You are {age} old")

def convert_temperature(request,temperature_c):
    t=float(temperature_c)
    t_f=t*(9.0/5.0)+32.0
    t_k=t+273.0
    return HttpResponse(f"Temperature in C: {t} [*C], in F: {t_f} [F], in K: {t_k}")

def sum_numbers(request,number1,number2):
    return HttpResponse(f"Sum of numbers n1={number1},n2={number2} is: {number1+number2}")

def calculator(request,mathematical_formula,number1,number2):
    if mathematical_formula.upper()=='SUMA':
        return HttpResponse(f"dzialanie matematyczne: {mathematical_formula}\
                            \ n1={number1},n2={number2}\
                            ,wynik={number1+number2}")
    elif mathematical_formula.upper()=='RÓŻNICA':
        return HttpResponse(f"dzialanie matematyczne: {mathematical_formula}\
                            \ n1={number1},n2={number2}\
                            ,wynik={number1-number2}")
    elif mathematical_formula.upper()=='MNOŻENIE':
        return HttpResponse(f"dzialanie matematyczne: {mathematical_formula}\
                            \ n1={number1},n2={number2}\
                            ,wynik={number1*number2}")
    elif mathematical_formula.upper()=='DZIELENIE':
        message=""
        error=False
        try:
            result=number1/number2
        except ZeroDivisionError as zde:
            message="nie wolno dzielić przez 0!"
            error=True
        if error:
            return HttpResponse(f"BŁĄD OPERACJI: {mathematical_formula}-{message}")
        else:
            return HttpResponse(f"dzialanie matematyczne: {mathematical_formula}\
                            \ n1={number1},n2={number2}\
                            ,wynik={number1/number2}")
    else:
        return HttpResponse(f"Nieznana formuła matematyczna dla operacji na liczbach:\
                            n1={number1},n2={number2}")

def hello_query(request):
    return HttpResponse(f"your query was {request.GET.get("q")}")

def special_view(request):
    return redirect('hello_html_view')

def post_example(request):
    if request.method=="POST":
        form=PersonForm(request.POST)
        if form.is_valid():
            name=form.cleaned_data['name']
            age=form.cleaned_data['age']
            job=form.cleaned_data['job']
            return HttpResponse(f"You posted: {name},{age},{job}")

    else:
        return HttpResponseNotAllowed(['POST'])

def submit_example(request):
    return render(request,"todos/submit.html")

def submit_django_form(request):
    form=PersonForm()
    return render(request,"todos/submit_django_form.html",{"form":form})

def demo_template_view(request):
    context={
        "name":"Mike"
        ,"age":30
        ,"skills":["Docker","SQL","Python","DJango"]
    }
    return render(request,"todos/context_demo.html",context)

def todos_view(request):
    if request.method=="POST":
        form=TodoForm(request.POST)
        if form.is_valid():
            todo=form.save()
            return HttpResponse("Todo succesfully created")
    else:
        form=TodoForm()
        todos=Todo.objects.all()
        return render(request,"todos/todos.html",{"form":form,"todos":todos})
    
def person_details(request,person_id):
    person=Person.objects.filter(id=person_id).first()
    return render(request,"todos/person_details.html",{"person":person})

def delete_todo(request,todo_id):
    todo=Todo.objects.filter(id=todo_id).first()
    todo.delete()
    return HttpResponse("todo deleted succesfully")

def toggle_todo_done(request,todo_id):
    todo=Todo.objects.filter(id=todo_id).first()
    todo.done=not todo.done
    todo.save()
    