
from django.contrib import admin
from django.urls import path
from realestate import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='Home'),
    path('about/', views.about, name='about'),
    path('agents/', views.agents, name='agents'),
]
