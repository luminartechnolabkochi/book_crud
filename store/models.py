from django.db import models

# Create your models here.

# schema:Book
# fields:title,author,price,pages,category,langugae,year

class Book(models.Model):

    title = models.CharField(max_length=200,unique=True)

    author = models.CharField(max_length=200)

    price = models.PositiveIntegerField()

    pages = models.PositiveIntegerField()

    category = models.CharField(max_length=200)

    language = models.CharField(max_length=200)

    year = models.CharField(max_length=20)

    