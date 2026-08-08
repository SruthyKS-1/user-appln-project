from django.core.paginator import Paginator, EmptyPage
from django.db.models import Q
from django.shortcuts import render, redirect
from bookapp.models import Book

# Create your views here.


def listbook(request):
    if 'username' not in request.session:
        return redirect('login')
    books = Book.objects.all()
    paginator = Paginator(books, 5)
    page_no = request.GET.get('page')
    try:
        page = paginator.get_page(page_no)
    except EmptyPage:
        page = paginator.page(page_no.num_pages)
    return render(request, 'user/userlistbook.html', {'books': books, 'page': page})


def bookdetails(request, book_id):
    book = Book.objects.get(id=book_id)
    return render(request, 'user/userbookdetails.html', {'book': book})


def searchbook(request):
    if 'username' not in request.session:
        return redirect('login')
    query = None
    books = None
    if 'q' in request.GET:
        query = request.GET.get('q')
        books = Book.objects.filter(Q(title__icontains=query) | Q(author__author__icontains=query)).distinct()
    else:
        books = []
    return render(request, 'user/usersearch.html', {'books': books, 'query': query})

