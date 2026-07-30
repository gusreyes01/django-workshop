from django.test import TestCase
from django.urls import reverse

from movies.models import Movie


class MovieViewsTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.movie = Movie.objects.create(name="Arrival", ranking=Movie.Ranking.EXCELLENT)
        Movie.objects.create(name="Blade Runner", ranking=Movie.Ranking.GOOD)

    def test_root_redirects_to_movie_list(self):
        response = self.client.get("/")
        self.assertRedirects(response, reverse("movies:movie_list"))

    def test_movie_list_is_ordered_and_escaped(self):
        Movie.objects.create(name="<script>alert(1)</script>")
        response = self.client.get(reverse("movies:movie_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Arrival")
        self.assertNotContains(response, "<script>alert(1)</script>")
        names = list(response.context["movies"].values_list("name", flat=True))
        self.assertEqual(names, sorted(names))

    def test_movie_detail_and_missing_movie(self):
        response = self.client.get(
            reverse("movies:movie_detail", kwargs={"pk": self.movie.pk})
        )
        self.assertContains(response, "Excellent")
        missing = self.client.get(reverse("movies:movie_detail", kwargs={"pk": 9999}))
        self.assertEqual(missing.status_code, 404)

    def test_movie_string_representation(self):
        self.assertEqual(str(self.movie), "Arrival")
