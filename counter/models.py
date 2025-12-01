from django.db import models


class PageStat(models.Model):
    total_hits = models.BigIntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.total_hits} hits"
