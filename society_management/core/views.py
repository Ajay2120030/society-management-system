from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings
from .models import Flat, MaintenanceBill,Society
from django.contrib import messages
from .models import User


def login_view(request):

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_active:

            login(request, user)

            print("User:", user.username)
            print("Role:", user.role)

            if user.role == 'ADMIN':
                return redirect('admin_dashboard')

            elif user.role == 'OWNER':
                return redirect('owner_dashboard')

            elif user.role == 'TENANT':
                return redirect('tenant_dashboard')

            else:
                print("Role not matched")

        else:
            print("Invalid credentials")

    return render(request, 'login.html')




@login_required
def admin_dashboard(request):

    societies = Society.objects.all()
    flats = Flat.objects.all()
    bills = MaintenanceBill.objects.all()

    context = {
        'societies': societies,
        'flats': flats,
        'bills': bills,

        # optional counts (useful for cards)
        'society_count': societies.count(),
        'flat_count': flats.count(),
        'bill_count': bills.count(),
    }

    return render(request, 'admin_dashboard.html', context)

@login_required
def owner_dashboard(request):

    if request.user.role != 'OWNER':
        return redirect('login')

    flats = Flat.objects.filter(owner=request.user)
    bills = MaintenanceBill.objects.filter(flat__owner=request.user)

    return render(request, 'owner_dashboard.html', {
        'flats': flats,
        'bills': bills
    })


@login_required
def tenant_dashboard(request):

    if request.user.role != 'TENANT':
        return redirect('login')

    flats = Flat.objects.filter(tenant=request.user)

    bills = MaintenanceBill.objects.filter(flat__tenant=request.user)

    return render(request, 'tenant_dashboard.html', {
        'flats': flats,
        'bills': bills
    })


def logout_view(request):

    logout(request)

    return redirect('login')

def send_owner_credentials(owner_email, username, password):

    subject = "Owner Account Created"

    message = f"""
    Your owner account has been created.

    Username: {username}
    Password: {password}

    Login here:
    http://127.0.0.1:8000/
    """

    send_mail(
        subject,
        message,
        settings.EMAIL_HOST_USER,
        [owner_email],
        fail_silently=False,
    )

@login_required
def create_owner(request):

    if request.user.role != 'ADMIN':
        return redirect('login')

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        owner = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            role="OWNER",
            is_active=True
        )

        send_owner_credentials(email, username, password)

        messages.success(request, "Owner created successfully")

        return redirect("admin_dashboard")

    return render(request, "create_owner.html")
