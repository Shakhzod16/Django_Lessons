from django.shortcuts import render , redirect
from django.http import HttpResponse
from .models import Post, Category
from .forms import RegisterForm
from django.db.models import Q



def index(request):
    post = Post.objects.all()
    category = Category.objects.all()
    return render(request, 'index.html', {'post': post, 'category': category})


def post_detail(request, slug):
    posts = Post.objects.get(slug__iexact=slug)
    return render(request, 'post_detail.html', {'posts': posts})


def category_detail(request, slug):
    category_detail = Category.objects.get(slug__iexact=slug)
    return render(request, 'category_detail.html', {'category_detail': category_detail})



def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form})


def search(request):
    query = request.GET.get('search')
    search_obj = Post.objects.filter(Q(title__icontains=query) | Q(content__icontains=query))
    return render(request, 'search.html', {'search_obj': search_obj})
    