from rest_framework import generics
from .models import Movie, Review
from .serializers import MovieSerializer, ReviewSerializer
from .filters import ReviewFilter
from django.shortcuts import render

def index(request):
    return render(request, "api/index.html")


# Movies list (paginated)
class MovieListView(generics.ListAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    search_fields = ["title", "actors"]  # Search movies by title or actor

# Reviews with filters + ordering
class ReviewListView(generics.ListAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    filterset_class = ReviewFilter
    ordering_fields = ["rating", "created_at"]  # Sorting
