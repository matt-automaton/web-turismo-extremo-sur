# clientes/forms.py
from django import forms
from .models import ClientePotencial, Caso
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import UserProfile

class ClientePotencialForm(forms.ModelForm):
    class Meta:
        model = ClientePotencial
        fields = ['RUT', 'nombre_completo', 'direccion', 'telefono', 'correo_electronico']

class CasoForm(forms.ModelForm):
    class Meta:
        model = Caso
        fields = ['cliente', 'descripcion']

class SignUpForm(UserCreationForm):
    user_type = forms.ChoiceField(choices=UserProfile.USER_TYPE_CHOICES)

    class Meta:
        model = User
        fields = ('username', 'password1', 'password2', 'user_type')