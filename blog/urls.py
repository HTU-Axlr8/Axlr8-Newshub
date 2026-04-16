from django.urls import path
from . import views


urlpatterns =[
    path("",views.BlogPostListView.as_view(),name="homepage"),
    path("/detail/<int:id>/",views.BlogPostDetailView.as_view(), name="details"),
    path("/create",views.BlogPostCreateView.as_view(),name="newpost"),
    path("/update/<int:id>/",views.BlogPostUpdateView.as_view(),name="updatepost"),
    path("/delete/<int:id>/",views.BlogPostDeleteView.as_view(),name="delete")
]