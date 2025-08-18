from django.urls import path, include
from .views import index, HomeView, login_view
# from .views import MovieListView, MovieDetailView, ShowListView, ShowDetailView

app_name = 'keylyt'

urlpatterns = [
    path('', index, name='index'),  # Changed name to 'index' to avoid duplicate 'home'
    path('home/', HomeView.as_view(), name='home'),  # Added trailing slash for consistency
    path('login/', login_view, name='login'),

    # Include allauth URLs for account + social login:
    

    # Movie and show routes (uncomment if needed)
    # path('movies/', MovieListView.as_view(), name='movie-list'),
    # path('movies/<uuid:pk>/', MovieDetailView.as_view(), name='movie-detail'),
    # path('shows/', ShowListView.as_view(), name='show-list'),
    # path('shows/<uuid:pk>/', ShowDetailView.as_view(), name='show-detail'),
]
