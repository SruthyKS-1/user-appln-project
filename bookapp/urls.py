from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.listbook, name='list'),
    path('create/', views.createbook, name='create'),
    path('author/', views.createauthor, name='author'),
    path('publication/', views.createpublication, name='publication'),
    path('update/<int:book_id>/', views.updatebook, name='update'),
    path('delete/<int:book_id>/', views.deletebook, name='delete'),
    path('details/<int:book_id>/', views.bookdetails, name='details'),
    path('search/', views.searchbook, name='search'),
]
