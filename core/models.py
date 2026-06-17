from django.db import models

class Lead(models.Model):
    SERVICE_CHOICES = [
        ('Study Abroad', 'Study Abroad'),
        ('Student Visa', 'Student Visa'),
        ('Tourist Visa', 'Tourist Visa'),
        ('Visiting Visa', 'Visiting Visa'),
    ]

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    service = models.CharField(max_length=50, choices=SERVICE_CHOICES)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name