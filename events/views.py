from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from .models import Event
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.http import HttpResponseForbidden

User = get_user_model()

# HOME
@login_required
def home(request):
    my_events = Event.objects.filter(creator=request.user).order_by('-date')
    other_events = Event.objects.exclude(creator=request.user).order_by('-date')

    return render(request, 'events/home.html', {
        'my_events': my_events,
        'other_events': other_events
    })

# REGISTER
def register_view(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username già esistente")
            return redirect("register")
        
        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect("home")

    return render(request, 'events/register.html')

# LOGIN
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Credenziali non valide")

    return render(request, "events/login.html")

# LOGOUT
def logout_view(request):
    logout(request)
    return redirect("login")

# CREA EVENTO
@login_required
def create_event_view(request):
    if request.method == 'POST':
        title = request.POST.get("title")
        description = request.POST.get("description")
        date = request.POST.get("date")

        Event.objects.create(
            title=title,
            description=description,
            date=date,
            creator=request.user,
        )
        return redirect("home")

    return render(request, "events/create_event.html")

# MODIFICA EVENTO
@login_required
def edit_event(request, event_id):
    event = get_object_or_404(Event, id=event_id, creator=request.user)

    if request.method == 'POST':
        event.title = request.POST.get("title")
        event.description = request.POST.get("description")
        event.date = request.POST.get("date")
        event.save()
        return redirect("profile")

    return render(request, "events/edit_event.html", {"event": event})

# ELIMINA EVENTO
@login_required
def delete_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    print("METHOD:", request.method)

    # controllo ownership
    if event.creator != request.user:
        return HttpResponseForbidden("Non autorizzato")

    # elimina SOLO con POST
    if request.method == 'POST':
        event.delete()
        return redirect("profile")

    # GET → pagina conferma
    return render(request, "events/delete_event.html", {"event": event})

# PROFILO
@login_required 
def profile(request):
    user_event = Event.objects.filter(creator=request.user)
    return render(request, "events/profile.html", {"events": user_event})

# MODIFICA PROFILO
@login_required
def edit_profile(request):
    if request.method == 'POST':
        request.user.username = request.POST.get("username")
        request.user.email = request.POST.get("email")
        request.user.bio = request.POST.get("bio")
        request.user.save()
        return redirect("profile")

    return render(request, "events/edit_profile.html")

# CAMBIO PASSWORD
@login_required
def change_password(request):
    if request.method == 'POST':
        new_password = request.POST.get("password")
        request.user.set_password(new_password)  
        request.user.save()
        update_session_auth_hash(request, request.user)
        return redirect("profile")

    return render(request, "events/change_password.html")

