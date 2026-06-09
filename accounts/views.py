from django.shortcuts import render, redirect, HttpResponse
from django.contrib.auth import authenticate, login, logout
# from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User


# Create your views here.


def register_page(request):
    if request.method == "POST":
        user_name = request.POST.get('username')
        user_email = request.POST.get('useremail')
        user_password = request.POST.get('userpassword')
        if User.objects.filter(username = user_name).exists():
            return render(request, "acc/register.html", {"error": "Username already exists"})
                  
        users = User.objects.create_user(username=user_name, email=user_email, password=user_password)
        users.save()
        
        return redirect('login')
        
    else:
        return render(request, 'acc/register.html')
        
    
def login_page(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('userpassword')
        
        users = authenticate(request, username = username, password = password)
        if users is not None:
            login(request, users)
            return redirect('dash')
        else:
            return render(request, 'acc/login.html')
    return render(request, 'acc/login.html')

