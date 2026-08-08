from django.contrib import messages
from django.core.paginator import Paginator, EmptyPage
from django.db.models import Q
from django.shortcuts import render, redirect
from .forms import BookForm, AuthorForm, PublicationForm, UpdateForm
from .models import Book

# Create your views here.


def createpublication(request):
    if 'username' not in request.session:
        return redirect('login')
    if request.method == 'POST':
        form = PublicationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('create')
    else:
        form = PublicationForm()

    return render(request, 'admin_/createpublication.html', {'form': form})


def createauthor(request):
    if 'username' not in request.session:
        return redirect('login')
    if request.method == 'POST':
        form = AuthorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('create')
    else:
        form = AuthorForm()

    return render(request, 'admin_/createauthor.html', {'form': form})


def createbook(request):
    if 'username' not in request.session:
        return redirect('login')
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        user_type = request.session['user_type']
        if form.is_valid():
            if user_type == 'admin':
                form.save()
                return redirect('list')
            else:
                messages.info(request, "Only admin can create the book")
    else:
        form = BookForm()

    return render(request, 'admin_/createbook.html', {'form': form})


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
    return render(request, 'admin_/listbook.html', {'books': books, 'page': page})


def bookdetails(request, book_id):
    book = Book.objects.get(id=book_id)
    return render(request, 'admin_/bookdetails.html', {'book': book})


def updatebook(request, book_id):
    book = Book.objects.get(id=book_id)
    if request.method == 'POST':
        form = UpdateForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            form.save()
            return redirect('list')
    else:
        form = UpdateForm(instance=book)

    return render(request, 'admin_/updatebook.html', {'form': form})


def deletebook(request, book_id):
    book = Book.objects.get(id=book_id)
    if request.method == 'POST':
        book.delete()
        return redirect('list')
    return render(request, 'admin_/delete.html', {'book': book})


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
    return render(request, 'admin_/search.html', {'books': books, 'query': query})

