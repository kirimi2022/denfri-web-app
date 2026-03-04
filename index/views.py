from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST, require_http_methods
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.csrf import csrf_protect
from django.http import JsonResponse
from .models import Vehicle, ImportRequest, CustomerProfile
from .forms import ImportRequestForm, RegisterForm, CustomerProfileForm


# Create your views here.
def index(request):
    vehicles = Vehicle.objects.all()
    context = {
        'vehicles': vehicles,
    }
    return render(request, 'index/index.html', context)


def vehicle_detail(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk)
    images = vehicle.images.all()
    context = {
        'vehicle': vehicle,
        'images': images,
    }
    return render(request, 'index/detail.html', context)


def calculator_page(request):
    """Render a full-page Streamlit iframe for the duty calculator."""
    return render(request, 'index/calculator.html')


def import_guide(request):
    """Render the complete import process guide page."""
    return render(request, 'index/import-guide.html')


def stock_list(request):
    """Render the complete stock list page with all vehicles."""
    vehicles = Vehicle.objects.all()
    context = {
        'vehicles': vehicles,
    }
    return render(request, 'index/stock-list.html', context)


def start_import_page(request):
    """Render the start import page with login/register and import request form."""
    
    # Handle POST requests (form submission, login, register)
    if request.method == 'POST':
        action = request.POST.get('action')
        
        # Handle Registration
        if action == 'register':
            register_form = RegisterForm(request.POST)
            if register_form.is_valid():
                user = register_form.save()
                login(request, user)
                messages.success(request, f'Welcome {user.first_name}! Account created successfully.')
                return redirect('customer_profile')
            else:
                for field, errors in register_form.errors.items():
                    for error in errors:
                        messages.error(request, f'{field}: {error}')
        
        # Handle Login
        elif action == 'login':
            email = request.POST.get('email')
            password = request.POST.get('password')
            # Try to authenticate with email (convert to username)
            from django.contrib.auth.models import User
            try:
                user_obj = User.objects.get(email=email)
                user = authenticate(request, username=user_obj.username, password=password)
            except User.DoesNotExist:
                user = None
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name}!')
                return redirect('customer_profile')
            else:
                messages.error(request, 'Invalid email or password.')
        
        # Handle Import Request Submission
        elif action == 'submit_request' and request.user.is_authenticated:
            import_form = ImportRequestForm(request.POST)
            if import_form.is_valid():
                import_request = import_form.save(commit=False)
                import_request.user = request.user
                import_request.save()
                messages.success(
                    request,
                    f'✓ Your import request has been submitted successfully! Our team will contact you within 24 hours.'
                )
                return redirect('import_success', pk=import_request.pk)
            else:
                for field, errors in import_form.errors.items():
                    for error in errors:
                        messages.error(request, f'{field}: {error}')
    
    context = {
        'import_form': ImportRequestForm(),
        'register_form': RegisterForm(),
    }
    return render(request, 'index/start-import.html', context)


def import_success(request, pk):
    """Display success page after import request is submitted"""
    import_request = get_object_or_404(ImportRequest, pk=pk)
    
    # Verify the import request belongs to the logged-in user or allow view if no user assigned
    if import_request.user and import_request.user != request.user:
        messages.error(request, 'You do not have permission to view this request.')
        return redirect('index_page')
    
    context = {
        'import_request': import_request,
    }
    return render(request, 'index/import-success.html', context)


def logout_view(request):
    """Handle user logout"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('index_page')
