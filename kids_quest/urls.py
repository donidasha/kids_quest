"""
URL configuration for kids_quest project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import include
from django.urls import path
from .import views
from django.contrib.auth.views import LogoutView, LoginView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name="home"),
    path('employee_info/', views.employee_info, name="employee_info"),
    path('employee/<int:employee_id>', views.employee_detail, name="employee_detail"),
    path('employees/', views.employee_list, name='employee_list'),
    path('custom_client_create/', views.client_create_view, name='client_create'),
    path('assign_team_event/', views.assign_team_event, name='assign_team_event'),
    path('events/', views.event_list, name="event_list")

]
urlpatterns += [
    path('accounts/', include('django.contrib.auth.urls'))
]
