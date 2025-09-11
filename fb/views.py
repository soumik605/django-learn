from django.shortcuts import render

# Create your views here.

def index(request):
  context = {"posts": "All posts listing"}
  return render(request, "fb/index.html", context)