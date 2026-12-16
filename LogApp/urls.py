"""
URL configuration for LogProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path('', views.loginn, name='login'),
    path('signup/', views.signup, name='signup'),
    path('dash/', views.dash, name='dash'),
    path('logout/', views.log_out, name='logout'),
    path('admin-login/', views.admin_login, name='adminlogin'),
    path('admin-panel/', views.admin_panel, name='adminpanel'),
    path('admin-logout/', views.admin_logout, name='adminlogout'),
    path('add-user/', views.add_user, name='adduser'),
    path('edit-user/<int:id>/', views.edit_user, name='edituser'),
    path('delete-user/<int:id>/', views.delete_user, name='deleteuser'),
    path('block-user/<int:id>/', views.block_user, name='blockuser'),
]
