from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from . import views

urlpatterns = [

    # ── AUTH ──────────────────────────────────────────────
    path('auth/signup/',          views.SignupView.as_view(),         name='signup'),
    path('auth/login/',           views.LoginView.as_view(),          name='login'),
    path('auth/logout/',          views.LogoutView.as_view(),         name='logout'),
    path('auth/token/refresh/',   TokenRefreshView.as_view(),         name='token_refresh'),
    path('auth/change-password/', views.ChangePasswordView.as_view(), name='change_password'),

    # ── USERS ─────────────────────────────────────────────
    path('users/',         views.UserListView.as_view(),   name='user_list'),
    path('users/me/',      views.MyProfileView.as_view(),  name='my_profile'),
    path('users/<int:pk>/', views.UserDetailView.as_view(), name='user_detail'),

    # ── POSTS (CRUD) ──────────────────────────────────────
    path('posts/',          views.PostListCreateView.as_view(), name='post_list_create'),
    path('posts/<int:pk>/', views.PostDetailView.as_view(),     name='post_detail'),
]