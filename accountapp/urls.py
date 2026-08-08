from django.urls import path
from . import views
urlpatterns = [

    path('', views.userregistration, name='role_register'),
    path('login/', views.loginpage, name='login'),
    path('logout/', views.logout, name='logout'),
]
