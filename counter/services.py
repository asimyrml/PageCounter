from django.db import transaction
from .models import PageStat

@transaction.atomic
def increment_page_view():
    stat, _ = PageStat.objects.select_for_update().get_or_create(pk=1)
    stat.total_hits += 1
    stat.save(update_fields=["total_hits"])
    return stat.total_hits
