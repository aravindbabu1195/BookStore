from django.conf import settings
from django.contrib import auth
from django.core.paginator import Paginator, EmptyPage
from django.db.models import Q
from django.shortcuts import render, redirect
from django.template.defaultfilters import title
from django.contrib import messages
from .models import Book,Cart,CartItem
from .form import AuthorForm, BookForm


# Create your views here.

def listbook(request):
    books = Book.objects.all()
    username = request.session.get('username')
    paginator = Paginator(books, 4)
    page_number = request.GET.get('page')

    try:
        page = paginator.get_page(page_number)

    except EmptyPage:
        page = paginator.page(page_number.num_pages)

    return render(request, 'admin/listbook.html', {'books': books, 'page': page,'username':username})


def detailsview(request, book_id):
    book = Book.objects.get(id=book_id)
    return render(request, 'admin/detailsview.html', {'book': book})


def deleteview(request, book_id):
    book = Book.objects.get(id=book_id)
    if request.method == 'POST':
        book.delete()
        return redirect('Bookapp:list')

    return render(request, 'admin/deleteview.html', {'book': book})


def createBook(request):
    books = Book.objects.all()
    if request.method == 'POST':

        form = BookForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()

            return redirect('Bookapp:list')
    else:
        form = BookForm()
    return render(request, 'admin/book.html', {'form': form, 'books': books})


def CreateAuthor(request):
    if request.method == 'POST':
        form = AuthorForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('Bookapp:list')
    else:
        form = AuthorForm()
    return render(request, 'admin/author.html', {'form': form})


def updateBook(request, book_id):
    book = Book.objects.get(id=book_id)

    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=book)

        if form.is_valid():
            form.save()

            return redirect('Bookapp:list')
    else:

        form = BookForm(instance=book)
    return render(request, 'admin/updateview.html', {'form': form})


def search(request):
    query = None
    books = None

    if 'q' in request.GET:

        query = request.GET.get('q')
        books = Book.objects.filter(Q(title__icontains=query))
    else:
        books = []

    context = {'books': books, 'query': query}
    return render(request, 'admin/search.html', context)


def logout(request):
    auth.logout(request)
    return redirect('accountapp:login1')



