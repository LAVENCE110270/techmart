# authentication/views.py

#from django.views.decorators.http import require_http_methods
#from django.views.decorators.csrf import csrf_exempt
#import json
#from rest_framework import status, permissions
#from rest_framework.decorators import api_view, permission_classes
#from rest_framework.response import Response
#from rest_framework.authtoken.models import Token
#from django.contrib.auth import login
#from django.http import HttpResponse
from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib import messages
from datetime import datetime
from .forms import RegisterForm  # Changed from .form to .forms
from .models import CustomUser

def register_view(request):
    print(f"Register view called with method: {request.method}")
    if request.method == 'POST':
        print("POST request received")
        print(f"POST data: {request.POST}")
        form = RegisterForm(request.POST)
        if form.is_valid():
            print("Form is valid")
            user = form.save()
            username = form.cleaned_data.get('username')
            email = form.cleaned_data.get('email')
            
            print(f"About to send email to: {email}")  # New debug line
            
            # Send welcome email
            try:
                print("Entering email try block")  # New debug line
                
                # Create email context
                email_context = {
                    'username': username,
                    'email': email,
                    'date': datetime.now().strftime('%B %d, %Y'),
                    'login_url': request.build_absolute_uri('/login/'),
                }
                
                print(f"Email context created: {email_context}")  # New debug line
                
                # Render email template
                html_message = render_to_string('Emails/welcome_emails.html', email_context)
                plain_message = strip_tags(html_message)
                
                print("Email template rendered successfully")  # New debug line
                print(f"HTML message length: {len(html_message)}")  # New debug line
                
                # Send email
                send_mail(
                    subject='Welcome to TechMart!',
                    message=plain_message,
                    from_email='test@example.com',  # Use simple from_email for testing
                    recipient_list=[email],
                    html_message=html_message,
                    fail_silently=False,
                )
                print(f"Welcome email sent to {email}")
                
            except Exception as e:
                print(f"Error sending email: {e}")
                import traceback
                traceback.print_exc()  # Print full error details
            
            messages.success(request, f'Account created for {username}! Check your email for welcome message.')
            login(request, user)
            return redirect('authentication:home')
        else:
            print("Form is invalid")
            print(f"Form errors: {form.errors}")
    else:
        form = RegisterForm()
   
    return render(request, 'registrations/register.html', {'form': form})

def login_view(request):
    print(f"Login view called with method: {request.method}")
    if request.method == 'POST':
        print("POST request received")
        print(f"POST data: {request.POST}")
        
        email = request.POST['email']
        password = request.POST['password']
        
        user = authenticate(request, username=email, password=password)
        print(f"Authentication result: {user}")
        
        if user is not None:
            print("Authentication successful")
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('authentication:home')  # This should work now
        else:
            print("Authentication failed")
            messages.error(request, 'Invalid email or password.')
   
    return render(request, 'registrations/login.html')

def home_view(request):
    # If user is NOT authenticated, redirect to landing page
    if not request.user.is_authenticated:
        return redirect('authentication:landing')
    
    return render(request, 'home.html')

# authentication/views.py - add this test view
def test_template(request):
    from django.http import HttpResponse
    return HttpResponse("Template test works!")
def landing_view(request):
    # If user is already logged in, redirect to home
   # if request.user.is_authenticated:
      #  return redirect('authentication:home')
    
    return render(request, 'landing.html')