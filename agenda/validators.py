from django.core.exceptions import ValidationError
from datetime import date

def validate_future_date(value):

    if value < date.today():
        raise ValidationError(
            'A data %(value)s é anterior a hoje.',
            params={'value': value},
        )   
    