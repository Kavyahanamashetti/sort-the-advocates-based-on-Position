from django.db import models

class Advocate(models.Model):
    POSITION_CHOICES = (
        ('Junior', 'Junior'),
        ('Senior', 'Senior'),
    )

    name = models.CharField(max_length=100)
    position = models.CharField(max_length=20, choices=POSITION_CHOICES)
    experience = models.IntegerField(help_text="Years of experience")
    successful_rate = models.FloatField(help_text="Success rate in percentage")
    rating = models.FloatField(default=0)

    def __str__(self):
        return self.name

