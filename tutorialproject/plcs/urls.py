from django.urls import path
from . import views

urlpatterns=[
    path("list_of_machines",views.list_of_machines,name="list_of_machines")
]