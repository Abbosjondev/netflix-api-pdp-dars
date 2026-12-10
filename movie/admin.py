from django.contrib import admin

from movie.models import Actor, Movie

# Register your models here.
admin.site.register([Actor, Movie])
