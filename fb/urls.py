from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard.index, name="root"),



    # account
    path("login/", views.account.login, name="login"),
    path("check_otp/", views.account.check_otp, name="check_otp"),
    path("register/", views.account.register, name="register"),
    path("logout/", views.account.logout, name="logout"), 


    # post
    path("create-post/", views.post.create_post, name="create-post"),
]