from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.utils.http import url_has_allowed_host_and_scheme
from contacts.models import TrustedContact

from .forms import RegisterForm


# Homepage
def home(request):
    return render(request, 'home.html')


# User registration
def register(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('login')

    else:

        form = RegisterForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


# User login
def user_login(request):

    next_url = request.POST.get('next') or request.GET.get('next')

    if request.method == 'POST':

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            if next_url and url_has_allowed_host_and_scheme(
                url=next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure()
            ):
                return redirect(next_url)

            return redirect('dashboard')

    else:

        form = AuthenticationForm(request)

    return render(
        request,
        'accounts/login.html',
        {'form': form}
    )


@login_required(login_url='login')
def dashboard(request):

    contacts = TrustedContact.objects.filter(
        user=request.user
    )

    context = {
        'contact_count': contacts.count(),

        'primary_contact_count': contacts.filter(
            is_primary=True
        ).count(),

        'recent_contacts': contacts.order_by(
            '-created_at'
        )[:3],
    }

    return render(
        request,
        'accounts/dashboard.html',
        context
    )

# User logout
@require_POST
@login_required(login_url='login')
def user_logout(request):

    logout(request)

    return redirect('login')