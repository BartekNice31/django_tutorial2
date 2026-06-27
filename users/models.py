from django.db import models
from datetime import datetime

class TypeJobUser(models.IntegerChoices):
    BLUE_WORKER=1,"BlueWorker"
    WHITE_WORKER=2,"WhiteWorker"

# Create your models here.
class UserModel(models.Model): 
    login=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    
    def __str__(self):
        return f"USER: {self.id}-{self.login}"
    
class Person(models.Model):
    firstname=models.CharField(max_length=100)
    lastname=models.CharField(max_length=100)
    age=models.IntegerField()
    job=models.CharField(max_length=100)
    job_type=models.IntegerField(choices=TypeJobUser.choices,null=True,blank=True)
    
    def __str__(self):
        return f"{self.firstname}-{self.lastname}-{self.job}"
    
class Employee(models.Model):
    firstname=models.CharField(max_length=100)
    lastname=models.CharField(max_length=100)
    age=models.IntegerField(default=25)
    email=models.EmailField(null=False,blank=False)
    type_worker=models.IntegerField(choices=TypeJobUser.choices,null=False,blank=False)
    date_employing=models.DateField(default=datetime.now)