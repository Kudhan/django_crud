from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from django.contrib.auth import get_user_model


User = get_user_model()

class Trip(models.Model):
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=2)  # ISO 3166-1 alpha-2 country code (e.g., 'US', 'FR')
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='trips')

    def __str__(self):
        return f"{self.city}, {self.country}"

    class Meta:
        ordering = ['-start_date']  # Optional: shows recent trips first


class Note(models.Model):
    EXCURSION_TYPES = (
        ('event', "Event"),
        ('dining', "Dining"),
        ('sightseeing', "Sightseeing"),
        ('shopping', "Shopping"),
        ('experience', "Experience"),
        ('other', "Other"),
    )

    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='notes')
    name = models.CharField(max_length=100)
    description = models.TextField()
    type = models.CharField(max_length=50, choices=EXCURSION_TYPES)
    img = models.ImageField(upload_to='notes/', blank=True, null=True)
    rating = models.PositiveSmallIntegerField(
        default=0,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(5)
        ]
    )

    def __str__(self):
        return f"{self.name} ({self.trip.city})"

    class Meta:
        ordering = ['-rating']  # Optional: sort notes by rating, highest first
