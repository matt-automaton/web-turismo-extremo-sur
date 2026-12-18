from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CasoForm, ClientePotencialForm, SignUpForm
from .models import Caso, ClientePotencial, UserProfile


def registrar_cliente(request):
    """Register a new potential client from the public or worker form."""
    if request.method == 'POST':
        form = ClientePotencialForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'clientes/cliente_registrado.html')
    else:
        form = ClientePotencialForm()
    return render(request, 'clientes/registrar_cliente.html', {'form': form})


@login_required
def listar_clientes(request):
    """List all potential clients in the worker dashboard."""
    clientes = ClientePotencial.objects.all()
    return render(request, 'main_page/worker_dashboard.html', {'clientes': clientes})


@login_required
def editar_cliente(request, cliente_id):
    """Edit an existing potential client."""
    cliente = get_object_or_404(ClientePotencial, id=cliente_id)
    if request.method == 'POST':
        form = ClientePotencialForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            return render(request, 'clientes/cliente_editado.html')
    else:
        form = ClientePotencialForm(instance=cliente)
    return render(request, 'clientes/editar_cliente.html', {'form': form})


@login_required
def borrar_cliente(request, cliente_id):
    """Delete a potential client."""
    cliente = get_object_or_404(ClientePotencial, id=cliente_id)
    cliente.delete()
    return render(request, 'clientes/cliente_eliminado.html')


def registrar_caso(request):
    """Register a new customer support case."""
    if request.method == 'POST':
        form = CasoForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'clientes/caso_registrado.html')
    else:
        form = CasoForm()
    return render(request, 'clientes/registrar_caso.html', {'form': form})


@login_required
def listar_casos(request):
    """List all customer support cases in the worker view."""
    casos = Caso.objects.select_related('cliente').all()
    return render(request, 'main_page/worker_casos.html', {'casos': casos})


def user_login(request):
    """Authenticate a user and redirect to their role-specific dashboard."""
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                profile, _ = UserProfile.objects.get_or_create(
                    user=user,
                    defaults={'user_type': 'customer'},
                )
                if profile.user_type == 'worker':
                    return redirect('worker_dashboard')
                if profile.user_type == 'customer':
                    return redirect('customer_dashboard')
                return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'clientes/login.html', {'form': form})


def user_logout(request):
    """Log out the current user and redirect to login."""
    logout(request)
    return redirect('login')


def register(request):
    """Register a new user account with a worker or customer profile."""
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            user_type = form.cleaned_data['user_type']
            user_profile, created = UserProfile.objects.get_or_create(
                user=user,
                defaults={'user_type': user_type},
            )
            if not created:
                user_profile.user_type = user_type
                user_profile.save()
            return redirect('login')
    else:
        form = SignUpForm()
    return render(request, 'clientes/register.html', {'form': form})


@login_required
def home(request):
    """Render the authenticated user home page."""
    return render(request, 'clientes/home.html')


def home_logged_off(request):
    """Render the public landing page."""
    return render(request, 'main_page/index.html')


def sobre_nosotros(request):
    """Render the About Us page."""
    return render(request, 'main_page/sobre_nosotros.html')


def donde_estamos(request):
    """Render the Locations page."""
    return render(request, 'main_page/donde_estamos.html')


@login_required
def worker_dashboard(request):
    """Render the worker dashboard listing potential clients."""
    clientes = ClientePotencial.objects.all()
    return render(request, 'main_page/worker_dashboard.html', {'clientes': clientes})


@login_required
def customer_dashboard(request):
    """Render the customer dashboard."""
    return render(request, 'main_page/customer_dashboard.html')
