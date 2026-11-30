from django import forms
from .models import Productos
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class ProductosForm(forms.ModelForm):
    class Meta:
        model = Productos
        fields = ['nombre', 'fabricante','fecha_adq']


class RegistroForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username","email","password1","password2"]