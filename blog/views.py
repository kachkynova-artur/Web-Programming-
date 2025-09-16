from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import Post

def home(request):
    posts = Post.objects.all()  # Получаем все посты из базы
    return render(request, 'blog/home.html', {'posts': posts})