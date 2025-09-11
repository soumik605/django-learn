from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard.index, name="root"),



    # account
    path("login/", views.account.login, name="login"),
    path("register/", views.account.register, name="register"),
    path("logout/", views.account.logout, name="logout"), 
]