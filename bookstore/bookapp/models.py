from django.db import models

# Create your models here.


genre_choice = {
    ('other', 'other'),
    ('novel', 'novel'),
    ('fiction', 'fiction'),
    ('non-fiction', 'non-fiction'),
    ('thriller', 'thriller'),
    ('romance', 'romance'),
    ('fantasy', 'fantasy'),
    ('science fiction', 'science fiction'),
    ('adventure', 'adventure'),
}


class Book(models.Model):

    title = models.CharField(max_length=200, unique=True)

    description = models.TextField(null=True, blank=True)

    price = models.DecimalField(max_digits=10, decimal_places=2)

    author = models.CharField(max_length=200)

    genre = models.CharField(max_length=200, choices=genre_choice, default='other')

    image = models.ImageField(upload_to='images', default='images/default.jpg', null=True, blank=True)



