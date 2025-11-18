from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage_view, name='home'),
    path('login/', views.login_view, name='login'),
    path('about/', views.about_view, name='about'),
    path('contact/', views.contact_view, name='contact'),
]