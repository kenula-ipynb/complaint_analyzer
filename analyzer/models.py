from django.db import models

class Complaint(models.Model):
    text = models.TextField()
    predicted_category = models.CharField(max_length=50, blank=True)
    confidence = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.predicted_category or 'Unclassified'} - {self.text[:30]}"