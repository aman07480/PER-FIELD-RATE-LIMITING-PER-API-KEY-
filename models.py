from django.db import models
from django.utils import timezone

class APIKey(models.Model):
    key = models.CharField(max_length=100, unique=True)
    owner = models.CharField(max_length=100)
    daily_quota = models.IntegerField(default=100)  # Total daily request limit
    field_quota = models.IntegerField(default=10)   # e.g., 'email' field limit
    used_today = models.IntegerField(default=0)
    field_usage = models.IntegerField(default=0)
    last_reset = models.DateField(default=timezone.now)

    def reset_if_needed(self):
        if self.last_reset != timezone.now().date():
            self.used_today = 0
            self.field_usage = 0
            self.last_reset = timezone.now().date()
            self.save()
