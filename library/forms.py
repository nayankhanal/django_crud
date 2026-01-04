from django.forms import ModelForm
from .models import Author, Book

class BookForm(ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'price', 'author']

class AuthorForm(ModelForm):
    class Meta:
        model = Author
        fields = ['name', 'email']