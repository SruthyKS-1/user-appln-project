from django.urls import path
from . import views

urlpatterns = [
    path('User-list/', views.listbook, name='user-list'),
    path('details/<int:book_id>/', views.bookdetails, name='user-book-details'),
    path('search/', views.searchbook, name='search'),
]
