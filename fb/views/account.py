from django.shortcuts import render, redirect
from django.contrib import messages
from fb.forms import CustomLoginForm
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as auth_logout


# Create your views here.

def login(request):
  if request.user.is_authenticated:
    return redirect("root")
  
  if request.method == "POST":
      form = CustomLoginForm(data=request.POST)
      if form.is_valid():
          user = form.get_user()
          auth_login(request, user)
          return redirect("root")
      else:
          messages.error(request, "Invalid username or password")
  else:
      form = CustomLoginForm()

  return render(request, "fb/account/login.html", {"form": form})





def register(request):
  if request.user.is_authenticated:
    return redirect("root")
  
  return render(request, "fb/account/register.html", {})




def logout(request):
  auth_logout(request)
  return redirect("login")