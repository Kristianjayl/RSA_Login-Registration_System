from django.shortcuts import render, redirect
from .forms import RegisterForm, LoginForm
from .models import UserAccount
from .rsa_utils import encrypt_password, decrypt_password

# Create your views here.


def index_view(request):
    return render(request, 'accounts/index.html')

def login_view(request):
    form = LoginForm()
             
    return render(request, 'accounts/login.html', {"form":form})

def register_view(request):
    form = RegisterForm

    return render(request, 'accounts/registration.html', {"form": form})

def success_view(request):
    return render(request, 'accounts/success.html')


