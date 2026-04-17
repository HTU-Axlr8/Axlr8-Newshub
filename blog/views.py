from django.shortcuts import render,redirect
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm,UserCreationForm,PasswordChangeForm
from django.contrib.auth.views import LoginView, LogoutView
from .forms import BlogPostCreateForm,BlogPostUpdateForm,BlogUserUpdateForm
from .models import BlogPost

# Create your views here.
def passwordchange(request):
    change_passkey = PasswordChangeForm()

    if change_passkey.is_valid:
        redirect("main.html")
    else:
        PasswordChangeForm()
    return render(request,"user/passwordchange.html",{"form":change_passkey})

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

class BlogUserLoginView(LoginView):
    template_name = "user/login.html"
    form_class = AuthenticationForm
    success_url = "/profile"

class BlogUserLogoutView(LogoutView):
    template_name = "user/logoutview"
    success_url= "/"

class BlogUserRegistrationView(CreateView):
    model = User
    form_class = UserCreationForm
    template_name = "registration.html"
    context_object_name = "user"
    success_url = "/profile"

class BlogUserProfile(DetailView):
    model = User
    template_name = "user/profile.html"
    context_object_name = "user"

class BlogUserUpdateView(UpdateView):
    model = User
    template_name = "user/update.html"
    form_class = BlogUserUpdateForm
    success_url = "/profile"

class  BlogUserDeleteView(DeleteView):
    model = User
    template_name = "user/delete.html"
    success_url = "/"