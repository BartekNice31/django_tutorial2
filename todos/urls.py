from django.urls import path
from . import views
#from views import *
urlpatterns=[
    path("hello_world",views.hello_world_view,name="hello world view-todos"),
    path("get_current_path",views.get_current_path,name="current path info-todos"),
    path("get_time_now",views.get_time_now,name="current datetime-todos"),
    path("hello_python",views.hello_python,name="hello python view-todos"),
    path("htmlrender",views.hello_html_view,name="hello_html_view"),
    path("helloname/<str:name>",views.hello_path,name="hello name"),
    path("hellofullname/<str:firstname>/<str:lastname>/<int:age>",
        views.hello_full_name,name="hello full name"),
    path("converttemperature/<str:temperature_c>",views.convert_temperature,
        name="convert temperature program"),
    path("sumofnumbers/<int:number1>/<int:number2>",views.sum_numbers,name="sum of two numbers"),
    path("simplecalculator/<str:mathematical_formula>/<int:number1>/<int:number2>"
        ,views.calculator
        ,name="prosty kalkulator"),
    path("helloquery",views.hello_query,name="hello query"),
    path("specialview",views.special_view,name="special view"),
    path("post_example",views.post_example,name="post_example"),
    path("submit_example",views.submit_example,name="submit_example"),
    path("submit_django_form",views.submit_django_form,name="submit_django_form"),
    path('demo_template_view',views.demo_template_view,name="demo_template_view"),
    path('todos',views.todos_view,name='todos_view'),
    path('person_details/<int:person_id>',views.person_details,name="person_details"),
    path('delete_todo/<int:todo_id>',views.delete_todo,name="delete_todo"),
    path('toggle_todo_done/<int:todo_id>',views.toggle_todo_done,name="toggle_todo_done")
]