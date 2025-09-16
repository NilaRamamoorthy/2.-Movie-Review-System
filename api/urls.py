from django.urls import path
from .views import MovieListView, ReviewListView, index

urlpatterns = [
    path("", index, name="index"),
    path("movies/", MovieListView.as_view(), name="movie-list"),
    path("reviews/", ReviewListView.as_view(), name="review-list"),
]
