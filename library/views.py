from django.shortcuts import render, redirect, get_object_or_404
from .models import Author, Book
from .forms import BookForm, AuthorForm

# Create your views here.

def author_list(request):
    authors = Author.objects.all()
    return render(request, 'library/author_list.html', {'authors': authors})

def author_create(request):
    # if request.method == "POST":
    #     Author.objects.create(
    #         name = request.POST['name'],
    #         email = request.POST['email']
    #     )
    #     return redirect('author_list')

    if request.method == "POST":
        form = AuthorForm(request.POST or None)
        
        if form.is_valid():
            form.save()
            return redirect('author_list')

    return render(request, 'library/author_form.html')

def author_update(request, pk):
    author = get_object_or_404(Author, pk=pk)

    # if request.method == "POST":
    #     author.name = request.POST['name']
    #     author.email = request.POST['email']
    #     author.save()
    #     return redirect('author_list')

    if request.method == "POST":
        form = AuthorForm(request.POST or None, instance=author)
        
        if form.is_valid():
            form.save()
            return redirect('author_list')

    return render(request, 'library/author_form.html', {'author': author})

def author_delete(request, pk):
    author = get_object_or_404(Author, pk=pk)
    author.delete()
    return redirect('author_list')

def book_list(request):
    books = Book.objects.all()
    return render(request, 'library/book_list.html', {'books': books})

def book_create(request):
    # if request.method == "POST":
    #     Book.objects.create(
    #         title = request.POST['title'],
    #         price = request.POST['price'],
    #         author_id = request.POST['author']
    #     )
    #     return redirect('book_list')

    if request.method == "POST":
        form = BookForm(request.POST or None)

        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()
    
    authors = Author.objects.all()
    # return render(request, 'library/book_form.html', {'authors': authors})
    return render(request, 'library/book_form.html', {'form': form})

def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if request.method == "POST":
        form = BookForm(request.POST or None, instance=book)

        if form.is_valid():
            form.save()
            return redirect('book_list')

    # if request.method == "POST":
    #     book.title = request.POST['title']
    #     book.price = request.POST['price']
    #     book.author_id = request.POST['author']
    #     book.save()
    #     return redirect('book_list')
    
    authors = Author.objects.all()
    return render(request, 'library/book_form.html', {'book': book, 'authors': authors})


def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    book.delete()
    return redirect('book_list')