from django import forms
from .models import Book, Publication, Author


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = '__all__'


class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['author']


class PublicationForm(forms.ModelForm):
    class Meta:
        model = Publication
        fields = ['publication']


class UpdateForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = '__all__'




