from django.urls import path

from movies.views import movie_detail, movie_list

app_name = "movies"

urlpatterns = [
    path("", movie_list, name="movie_list"),
    path("<int:pk>/", movie_detail, name="movie_detail"),
]
