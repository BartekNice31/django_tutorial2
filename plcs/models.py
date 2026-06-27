from django.db import models
from datetime import datetime
# Create your models here.

class ProductionLine(models.IntegerChoices):
    production1=1,"Production line 1"
    production2=2,"Production line 2"
    production3=3,"Production line 3"
    production4=4,"Production line 4"

class Machine(models.Model):
    name=models.CharField(max_length=60)
    production_line=models.IntegerField(choices=ProductionLine.choices,null=False,blank=False)
    
    def __str__(self):
        return f"{self.name}--{self.production_line}"

class TypePLC(models.IntegerChoices):
    PLC1=1,"S7-300/400"
    PLC2=2,"S7-1200"
    PLC3=3,"S7-1500"

class PLC(models.Model):
    ip_address=models.CharField(max_length=17)
    profinet_name=models.CharField(max_length=60)
    type_plc=models.IntegerField(choices=TypePLC.choices,default=TypePLC.PLC1,null=True,blank=True)
    date_create=models.DateField(null=True,blank=True,default=datetime.now)
    
    machine_plc=models.ForeignKey(Machine,on_delete=models.CASCADE,related_name='machines',null=True,blank=True)
    
    def __str__(self):
        return f"{self.ip_address},{self.profinet_name},{self.type_plc},{self.date_create}"
