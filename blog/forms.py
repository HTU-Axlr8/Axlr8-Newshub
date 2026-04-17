from django.forms import ModelForm
from django.contrib.auth.models import User
from .models import BlogPost

class BlogPostCreateForm(ModelForm):
    model = BlogPost
    fields ="__all__"

class BlogPostUpdateForm(ModelForm):
    model = BlogPost
    fields = "__all__"

class BlogUserUpdateForm(ModelForm):
    model = User
    fields = "__all__"