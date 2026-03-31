from django.db import models

class Issue(models.Model):
    issue_type = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    description = models.TextField()
    photo = models.ImageField(upload_to='photos/', null=True, blank=True)
    status = models.CharField(max_length=50, default="Pending")
    ref = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.ref