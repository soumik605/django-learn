from django.shortcuts import render, redirect
from django.contrib import messages
from fb.forms import CustomLoginForm, OtpForm
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as auth_logout
import random
from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings
from fb.models import User
from datetime import timedelta


# Create your views here.

def login(request):
  if request.user.is_authenticated:
    return redirect("root")
  
  if request.method == "POST":
      form = CustomLoginForm(data=request.POST)
      print(request.POST)
      print(form)
      if form.is_valid():
          user = form.get_user()
          print(user)

          otp = str(random.randint(100000, 999999))
          user.last_otp = otp
          user.last_otp_sent_at = timezone.now()
          user.save()

          request.session['otp_user'] = user.email

          send_mail(
              subject="Your Login OTP",
              message=f"Your OTP is {otp}. It is valid for 5 minutes.",
              from_email=settings.DEFAULT_FROM_EMAIL,
              recipient_list=[user.email],
          )

          messages.success(request, "OTP sent to your email.")
          

          # auth_login(request, user)
          return redirect("check_otp")
      else:
          messages.error(request, "Invalid email or password")
  else:
      form = CustomLoginForm()

  return render(request, "fb/account/login.html", {"form": form})



def check_otp(request):
  otp_user = request.session.get('otp_user') 

  if not otp_user:
    return redirect("login")

  if request.method == "POST":
    form = OtpForm(data=request.POST)

    entered_otp = request.POST.get("otp")
    email = request.session.get("otp_user")

    if not email:
      messages.error(request, "Session expired. Please login again.")
      return redirect("login")

    try:
      user = User.objects.get(email=email)
    except User.DoesNotExist:
      messages.error(request, "User not found.")
      return redirect("login")
    print("user", user.__dict__)
    print(timezone.now() - user.last_otp_sent_at)
    print(timedelta(minutes=5))
    print(timezone.now() - user.last_otp_sent_at < timedelta(minutes=5))
    print(user.last_otp, entered_otp)

    if ( user.last_otp == int(entered_otp) and user.last_otp_sent_at and timezone.now() - user.last_otp_sent_at < timedelta(minutes=5)):
      auth_login(request, user)
      messages.success(request, "Login successful!")
      print("pass")
      return redirect("root")
    else:
      print("failed")
      print(form.errors)
      messages.error(request, "Invalid or expired OTP.")
  else:
    form = OtpForm()

  
  print("otp_user", otp_user)

  return render(request, "fb/account/check_otp.html", {"form": form, "otp_user": otp_user})
      



def register(request):
  if request.user.is_authenticated:
    return redirect("root")
  
  return render(request, "fb/account/register.html", {})




def logout(request):
  auth_logout(request)
  return redirect("login")