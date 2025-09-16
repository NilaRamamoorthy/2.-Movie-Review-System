import django_filters
from .models import Review

class ReviewFilter(django_filters.FilterSet):
    min_rating = django_filters.NumberFilter(field_name="rating", lookup_expr="gte")
    max_rating = django_filters.NumberFilter(field_name="rating", lookup_expr="lte")
    movie = django_filters.CharFilter(field_name="movie__title", lookup_expr="icontains")
    reviewer = django_filters.CharFilter(field_name="reviewer", lookup_expr="icontains")

    class Meta:
        model = Review
        fields = ["movie", "reviewer", "min_rating", "max_rating"]
