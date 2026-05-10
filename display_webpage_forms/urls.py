"""
URL configuration for display_webpage_forms project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from display.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('select_multiple/',select_multiple,name='select_multiple'),
    path('select_mul_name/',select_mul_name,name='select_mul_name'),
    path('multiple_select/',multiple_select,name='multiple_select'),
    path('multiple_ARselect/',multiple_ARselect,name='multiple_ARselect'),
]
