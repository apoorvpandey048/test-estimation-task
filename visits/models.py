from django.db import models


class Worker(models.Model):
    """Worker model representing field workers who visit units."""
    name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class Unit(models.Model):
    """Unit model representing locations that workers need to visit."""
    name = models.CharField(max_length=255)
    worker = models.ForeignKey(
        Worker,
        on_delete=models.CASCADE,
        related_name='units'
    )

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class Visit(models.Model):
    """Visit model tracking when a worker visits a unit with GPS coordinates."""
    unit = models.ForeignKey(
        Unit,
        on_delete=models.CASCADE,
        related_name='visits'
    )
    datetime = models.DateTimeField(auto_now_add=True)
    latitude = models.FloatField()
    longitude = models.FloatField()

    def __str__(self):
        return f"{self.unit.name} - {self.datetime}"

    class Meta:
        ordering = ['-datetime']
