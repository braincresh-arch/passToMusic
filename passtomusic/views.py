from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Event
from users.models import User
from django.contrib import messages

#HOME
def home(request):
    events = Event.objects.all().order_by('-date')
    return render(request, 'home.html', {'events':events})

#REGISTER
def register_view(request):
    if request.method=='POST':
        username=request.POST.get("username")
        password=request.POST.get("password")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username già esistente")
            return redirect("register")
        
        user = User.objects.create_user(usrename=username, password=password)
        login(request, user)
        return redirect("home")
    return render(request, 'register.html')

#LOGIN
def login_view(request):
    if request.method=='POST':
        username=request.POST.get("username")
        password=request.POST.get("password")
        user=authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Credenziali non valide")
    return render(request, "login.html")

#LOGOUT
def logout_view(request):
    logout(request)
    return redirect("login")

#CREA EVENTO
@login_required
def create_event(request):
    if request.method == 'POST':
        title = request.POST.get("title")
        description = request.POST.get("description")
        date = request.POST.get("date")

        Event.objects.create(
            title = title,
            description = description,
            date = date,
            creator = request.User,
        )
        return redirect("home")
    return render(request, "create_event.html")

#PROFILO
@login_required 
def profile(request):
    user_event = Event.objects.filter(creator=request.user)
    return render(request, "profile.html", {"user":request.user, "events": user_event})
# Create your views here.
