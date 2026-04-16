from django.shortcuts import render
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from .forms import BlogPostCreateForm,BlogPostUpdateForm
from .models import BlogPost

# Create your views here.
class BlogPostListView(ListView):
    model =BlogPost
    template_name = "main.html"
    context_object_name ="posts"

class BlogPostDetailView(DetailView):
    model = BlogPost
    template_name = "detail.html"
    context_object_name = "posts"

class BlogPostCreateView(CreateView):
    model = BlogPost
    template_name = "create.html"
    form_class = BlogPostCreateForm
    context_object_name = "post"

class BlogPostUpdateView(UpdateView):
    model = BlogPost
    template_name = "update.html"
    form_class = BlogPostUpdateForm
    context_object_name = "post"

class BlogPostDeleteView(DeleteView):
    model = BlogPost
    template_name = "delete.html"
    context_object_name = "post"