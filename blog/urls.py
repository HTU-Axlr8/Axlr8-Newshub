from django.urls import path
from . import views


urlpatterns =[
    path("",views.BlogPostListView.as_view(),name="homepage"),
    path("detail/<int:id>/",views.BlogPostDetailView.as_view(), name="details"),
    path("create",views.BlogPostCreateView.as_view(),name="newpost"),
    path("update/<int:id>/",views.BlogPostUpdateView.as_view(),name="updatepost"),
    path("delete/<int:id>/",views.BlogPostDeleteView.as_view(),name="delete"),

    path("profile/<int:id>/",views.BlogUserProfile.as_view(),name="profile"),
    path("profile/edit/",views.BlogUserUpdateView.as_view(),name="userupdate"),
    path("profile/delete/",views.BlogUserDeleteView.as_view(),name="profiledelete"),
    path("profile/password/edit/",views.passwordchange(),name="passwordchange"),
    path("signin/",views.BlogUserLoginView.as_view(),name="login"),
    path("signout/",views.BlogUserLogoutView.as_view(),name="logout"),
    path("signup/",views.BlogUserLogoutView.as_view(),name="register")
]