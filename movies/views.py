from django.shortcuts import get_object_or_404, render

from movies.models import Movie


def movie_list(request):
    return render(request, "movies/movie_list.html", {"movies": Movie.objects.all()})


def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    return render(request, "movies/movie_detail.html", {"movie": movie})
