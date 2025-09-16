from django.core.management.base import BaseCommand
from api.models import Movie, Review, Genre
from datetime import date, timedelta

class Command(BaseCommand):
    help = "Seed database with sample genres, movies, and reviews"

    def handle(self, *args, **kwargs):
        # Clear old data
        Review.objects.all().delete()
        Movie.objects.all().delete()
        Genre.objects.all().delete()

        # Create genres
        genres = ["Action", "Drama", "Comedy", "Thriller", "Sci-Fi", "Romance"]
        genre_objs = {g: Genre.objects.create(name=g) for g in genres}

        # Movies with fixed actors + genre
        movies_data = [
            {"title": "Inception", "actors": "Leonardo DiCaprio, Joseph Gordon-Levitt", "genre": "Sci-Fi"},
            {"title": "The Dark Knight", "actors": "Christian Bale, Heath Ledger", "genre": "Action"},
            {"title": "Titanic", "actors": "Leonardo DiCaprio, Kate Winslet", "genre": "Romance"},
            {"title": "Interstellar", "actors": "Matthew McConaughey, Anne Hathaway", "genre": "Sci-Fi"},
            {"title": "The Matrix", "actors": "Keanu Reeves, Laurence Fishburne", "genre": "Sci-Fi"},
            {"title": "The Godfather", "actors": "Marlon Brando, Al Pacino", "genre": "Drama"},
        ]

        movie_objs = []
        for i, m in enumerate(movies_data):
            movie = Movie.objects.create(
                title=m["title"],
                actors=m["actors"],
                genre=genre_objs[m["genre"]],
                release_date=date(2000, 1, 1) + timedelta(days=365 * i),
            )
            movie_objs.append(movie)

        # Reviews per movie
        reviews_data = {
            "Inception": [
                ("Alice", 9, "Mind-bending and visually stunning!"),
                ("Bob", 8, "Great concept, loved the ending."),
                ("Charlie", 7, "Complex but rewarding."),
            ],
            "The Dark Knight": [
                ("David", 10, "Heath Ledger as Joker is legendary."),
                ("Eva", 9, "Dark, gritty, and powerful."),
                ("Frank", 8, "One of the best superhero movies."),
            ],
            "Titanic": [
                ("Alice", 9, "Heartbreaking love story."),
                ("Bob", 8, "Beautiful visuals and music."),
                ("Eva", 7, "A bit long but worth it."),
            ],
            "Interstellar": [
                ("Charlie", 10, "Masterpiece of science fiction."),
                ("David", 9, "Hans Zimmer's music is amazing."),
                ("Frank", 8, "Loved the space visuals."),
            ],
            "The Matrix": [
                ("Alice", 10, "Revolutionary action scenes."),
                ("Charlie", 9, "Neo is iconic."),
                ("Bob", 8, "Still holds up today."),
            ],
            "The Godfather": [
                ("David", 10, "The greatest crime film ever."),
                ("Eva", 9, "Marlon Brando was incredible."),
                ("Frank", 9, "Cinematic perfection."),
            ],
        }

        for movie in movie_objs:
            for reviewer, rating, comment in reviews_data.get(movie.title, []):
                Review.objects.create(
                    movie=movie,
                    reviewer=reviewer,
                    rating=rating,
                    comment=comment,
                )

        self.stdout.write(self.style.SUCCESS("✅ Database seeded with movies + rich sample reviews"))
