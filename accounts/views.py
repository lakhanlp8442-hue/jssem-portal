from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .models import UserProfile


def register_view(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        role = request.POST.get('role', 'author')
        affiliation = request.POST.get('affiliation', '').strip()
        whatsapp_number = request.POST.get('whatsapp_number', '').strip()

        if role not in ['author', 'reviewer']:
            role = 'author'

        if User.objects.filter(username=email).exists():
            messages.error(request, 'This email is already registered.')
            return redirect('register')

        name_parts = full_name.split(' ', 1)
        first_name = name_parts[0]
        last_name = name_parts[1] if len(name_parts) > 1 else ''

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )

        UserProfile.objects.create(
            user=user,
            role=role,
            affiliation=affiliation,
            whatsapp_number=whatsapp_number
        )

        login(request, user)
        return redirect('dashboard')

    return render(request, 'accounts/register.html')


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        selected_role = request.POST.get('role', '')

        user = authenticate(request, username=email, password=password)
        if user is not None:
            profile, _ = UserProfile.objects.get_or_create(user=user)
            if selected_role and profile.role != selected_role:
                messages.error(request, f'This account is registered as {profile.get_role_display()}.')
                return redirect('login')

            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid email or password.')

    return render(request, 'accounts/login.html')


@login_required
def dashboard_redirect(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    if profile.role == 'editor' or request.user.is_superuser:
        return redirect('editor_dashboard')
    elif profile.role == 'reviewer':
        return redirect('reviewer_dashboard')
    return redirect('author_dashboard')


def logout_view(request):
    logout(request)
    return redirect('home')