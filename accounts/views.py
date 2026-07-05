from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import PasswordChangeForm
from .forms import CustomUserCreationForm, CustomLoginForm, ForgotPasswordForm

def register_view(request):
    """
    Handles user signup.
    """
    if request.user.is_authenticated:
        return redirect('/dashboard/')

    if request.method == 'POST':
        form = CustomUserCreationForm(data=request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            # Set email as lower case for case-insensitivity
            user.email = user.email.lower()
            # Save password securely using set_password inside save
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request, "Registration successful! You can now log in.")
            return redirect('accounts:login')
    else:
        form = CustomUserCreationForm()
        
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    """
    Handles user sign in.
    """
    if request.user.is_authenticated:
        return redirect('/dashboard/')

    if request.method == 'POST':
        form = CustomLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email').lower()
            password = form.cleaned_data.get('password')
            user = authenticate(request, email=email, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {user.full_name or user.email}!")
                from profiles.models import StudentProfile
                try:
                    profile = StudentProfile.objects.get(user=user)
                    if not profile.is_onboarding_complete:
                        return redirect('profiles:onboarding')
                except StudentProfile.DoesNotExist:
                    return redirect('profiles:onboarding')
                return redirect('dashboard:index')
            else:
                messages.error(request, "Invalid email or password.")
    else:
        form = CustomLoginForm()
        
    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    """
    Logs out the active user and redirects to landing page.
    """
    logout(request)
    messages.info(request, "You have been logged out successfully.")
    return redirect('landing')


def forgot_password_view(request):
    """
    Mocks password recovery by verifying email exists and outputting simulation to console.
    """
    if request.method == 'POST':
        form = ForgotPasswordForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email').lower()
            # Log password reset trigger to developer stdout console
            print("\n" + "="*60)
            print(f"[MOCK PASSWORD RESET] Request triggered for: {email}")
            print("Instruction: Authenticate first and use Change Password route directly in app.")
            print("="*60 + "\n")
            
            messages.success(
                request, 
                "Password reset email simulated! Check your terminal console logs for details."
            )
            return render(request, 'accounts/forgot_password.html', {'form': form, 'success': True})
    else:
        form = ForgotPasswordForm()
        
    return render(request, 'accounts/forgot_password.html', {'form': form})


@login_required
def change_password_view(request):
    """
    Allows authenticated users to change their account password.
    """
    if request.method == 'POST':
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()
            # Keep the user logged in after password changes
            update_session_auth_hash(request, user)
            messages.success(request, "Your password was successfully updated!")
            return redirect('/dashboard/')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = PasswordChangeForm(user=request.user)
        
    return render(request, 'accounts/change_password.html', {'form': form})
