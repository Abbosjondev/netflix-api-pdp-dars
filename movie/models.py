from django.db import models
from django.conf import settings

# Create your models here.


class Movie(models.Model):
    name = models.CharField(max_length=50)
    year = models.PositiveSmallIntegerField()
    imdb = models.DecimalField(max_digits=3, decimal_places=1)
    genre = models.CharField(max_length=50)


class Actor(models.Model):
    class Gender(models.TextChoices):
        UNKNOWN = 'unknown', 'Unknown'
        MALE = 'male', 'Male'
        FEMALE = 'female', 'Female'
    name = models.CharField(max_length=50)
    birthdate = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=10, choices=Gender.choices, default=Gender.UNKNOWN)

    movies = models.ManyToManyField(Movie, related_name='actors', blank=True)


class Comment(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='comments')
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
