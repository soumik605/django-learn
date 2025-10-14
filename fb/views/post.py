from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from fb.models import Post
from fb.forms.post import PostCreateForm


@login_required(login_url="login")
def create_post(request):
  form = PostCreateForm(request.POST)