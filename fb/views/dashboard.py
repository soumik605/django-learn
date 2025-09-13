from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from fb.models import Post


@login_required(login_url="login")
def index(request):
  posts = Post.objects.all()
  return render(request, "fb/dashboard/index.html", {"posts" : posts})
