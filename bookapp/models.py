from django.db import models

# Create your models here.


class Author(models.Model):
    author = models.CharField(max_length=200)

    def __str__(self):
        return self.author


class Publication(models.Model):
    publication = models.CharField(max_length=200)

    def __str__(self):
        return self.publication


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, max_length=200, on_delete=models.CASCADE)
    publication = models.ManyToManyField(Publication, max_length=200)
    price = models.IntegerField()
    quantity = models.IntegerField()
    image = models.ImageField(upload_to='media_book', blank=True, null=True)

    def __str__(self):
        return self.title