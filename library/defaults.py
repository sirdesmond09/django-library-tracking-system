from django.utils import timezone


def default_due_date():
    return timezone.now() + timezone.timedelta(days=14)
