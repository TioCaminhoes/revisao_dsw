from django.core.exceptions import ValidationError
from django.utils import timezone

def validate_future_date(value):

    today = timezone.now().date()
    if value.date() < today:
        raise ValidationError(
            'A data %(value)s é anterior a hoje.',
            params={'value': value},
        )   
    