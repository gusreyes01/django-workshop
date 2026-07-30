from django.db import models


# Create your models here.
class Movie(models.Model):
    class Ranking(models.TextChoices):
        TERRIBLE = "1", "Terrible"
        BAD = "2", "Bad"
        AVERAGE = "3", "Average"
        GOOD = "4", "Good"
        EXCELLENT = "5", "Excellent"

    name = models.CharField(max_length=200)
    ranking = models.CharField(
        choices=Ranking.choices,
        max_length=1,
        null=True,
        blank=True,
    )

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name
