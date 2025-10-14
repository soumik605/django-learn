from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from fb.models import Post
from fb.forms.post import PostCreateForm


@login_required(login_url="login")
def index(request):
  posts = Post.objects.all()
  form = PostCreateForm()
  return render(request, "fb/dashboard/index.html", {"posts" : posts, "form": form})
