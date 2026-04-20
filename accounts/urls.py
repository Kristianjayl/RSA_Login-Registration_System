from django.urls import path
from . import views

## Aadi ngadi tat mga urls ha Application level

urlpatterns = [
    path('', views.index_view, name='index'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('success/', views.success_view, name='success'),
    

]
