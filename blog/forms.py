from django.forms import ModelForm
from .models import BlogPost

class BlogPostCreateForm(ModelForm):
    model = BlogPost
    fields ="__all__"

class BlogPostUpdateForm(ModelForm):
    model = BlogPost
    fields = "__all__"