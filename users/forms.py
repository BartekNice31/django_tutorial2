from django import forms
from .models import UserModel

class UserForm(forms.Form):
    id=forms.IntegerField()
    login=forms.CharField(min_length=10,max_length=100)
    email=forms.EmailField(min_length=10,max_length=100)
    password=forms.CharField(
        min_length=10
        ,max_length=100
        ,widget=forms.PasswordInput()
    )

class UserDetailsForm(forms.Form):
    firstname=forms.CharField(min_length=10,max_length=100,required=True,label='Users firstname')
    lastname=forms.CharField(min_length=10,max_length=100,required=True,label='Users lastname')
    city=forms.CharField(min_length=10,max_length=50,required=True,label='Users city living')
    hobbys=forms.CharField(min_length=10,max_length=300,required=False,label='Users hobbys')
    
class UserFormModel(forms.ModelForm):
    class Meta:
        model=UserModel
        fields=['login','email','password']