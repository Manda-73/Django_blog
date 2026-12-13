from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'accounts'
LOGOUT_REDIRECT_URL="blog:home"
urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page=LOGOUT_REDIRECT_URL), name='logout'),
    path('register/', views.register, name='register'),
]