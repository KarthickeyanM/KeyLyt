from django.db import models
import uuid
import os
import re

# Enums
class ShowStatus(models.TextChoices):
    ONGOING = "OnGoing", "On Going"
    OVER = "Over", "Over"
    
def slugify(value):
        return re.sub(r'[^a-zA-Z0-9_-]', '_', value)

class Genre(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Catalog(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class Director(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
def movie_thumbnail_upload_path(instance, filename):

    title_slug = slugify(instance.title)
    base, ext = os.path.splitext(filename)
    return f'movies/{title_slug}/thumbnails/{base}{ext}'


def movie_upload_path(instance, filename):

    title_slug = slugify(instance.title)
    base, ext = os.path.splitext(filename)

    return f'movies/{title_slug}/main_video{ext}'

class Movie(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255)
    release_date = models.DateTimeField()
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    director = models.ForeignKey(Director, on_delete=models.CASCADE)
    video_url = models.FileField(upload_to=movie_upload_path, null=True, blank=True)
    thumbnail = models.ImageField(upload_to=movie_thumbnail_upload_path, null=True, blank=True)

    def __str__(self):
        return self.title

class Actor(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    movies = models.ManyToManyField(Movie, related_name="actors")

    def __str__(self):
        return self.name

# class Comment(models.Model):
#     id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
#     content = models.TextField()
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     movie = models.ForeignKey(Movie, on_delete=models.CASCADE)

#     def __str__(self):
#         return f"{self.user.email} - {self.movie.title}"

class Show(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255)
    description = models.TextField()
    status = models.CharField(max_length=10, choices=ShowStatus.choices)
    language = models.CharField(max_length=50)
    director = models.ForeignKey(Director, on_delete=models.CASCADE)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE, null=True, blank=True)
    actors = models.ManyToManyField(Actor, related_name="shows")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class Season(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    show = models.ForeignKey(Show, on_delete=models.CASCADE, related_name="seasons")
    season_number = models.PositiveIntegerField()
    release_date = models.DateField()

    def __str__(self):
        return f"{self.show.title} - Season {self.season_number}"

def episode_thumbnail_upload_path(instance, filename):
    
    show_title = slugify(instance.season.show.title)
    season_number = instance.season.season_number
    episode_number = instance.episode_number
    base, ext = os.path.splitext(filename)

    return f'shows/{show_title}/season_{season_number}/thumbnails/episode_{episode_number}{ext}'

    
def episode_upload_path(instance, filename):
    show_title = slugify(instance.season.show.title)
    season_number = instance.season.season_number
    episode_number = instance.episode_number
    base, ext = os.path.splitext(filename)

    return f'shows/{show_title}/season_{season_number}/episode_{episode_number}{ext}'

class Episode(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    season = models.ForeignKey(Season, on_delete=models.CASCADE, related_name="episodes")
    episode_number = models.PositiveIntegerField()
    title = models.CharField(max_length=255)
    synopsis = models.TextField()
    video_url = models.FileField(upload_to=episode_upload_path, null=True, blank=True)
    thumbnail = models.ImageField(upload_to=episode_thumbnail_upload_path, null=True, blank=True)
    air_date = models.DateField()
    duration_mins = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.title} (S{self.season.season_number}E{self.episode_number})"
    
