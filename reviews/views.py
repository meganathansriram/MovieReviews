from django.shortcuts import render, get_object_or_404
from .models import Movie, Review

def home(request):
    movies = Movie.objects.all()
    reviews = Review.objects.select_related('movie').order_by('-created_at')[:10]
    return render(request, 'reviews/home.html', {'movies': movies, 'reviews': reviews})

def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    reviews = Review.objects.filter(movie=movie).order_by('-created_at')
    return render(request, 'reviews/movie_detail.html', {'movie': movie, 'reviews': reviews})
