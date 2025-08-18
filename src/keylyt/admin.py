from django.contrib import admin
from .models import Genre, Catalog, Director, Movie, Show, Season, Episode

# Register your models here.
admin.site.register(Genre)
admin.site.register(Catalog)
admin.site.register(Director)
admin.site.register(Movie)
admin.site.register(Show)
admin.site.register(Season)
admin.site.register(Episode)