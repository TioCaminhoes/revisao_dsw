from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from .validators import validate_future_date


class Event(models.Model):
    title = models.CharField(max_length=200, validators=[MinValueValidator(1)])
    data = models.DateField(validators=[validate_future_date])
    capacity = models.PositiveBigIntegerField()
    is_online = models.BooleanField(default=False)
    link = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['data']

