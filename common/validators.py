from datetime import date

from django.utils import timezone
from rest_framework.exceptions import ValidationError


def validate_user_age(token):
    if not token:
        raise ValidationError(
            "Укажите дату рождения, чтобы создать продукт."
        )

    birthdate = token.get("birthdate")

    if not birthdate:
        raise ValidationError(
            "Укажите дату рождения, чтобы создать продукт."
        )

    try:
        birthdate = date.fromisoformat(str(birthdate))
    except (ValueError, TypeError):
        raise ValidationError("Некорректная дата рождения в токене.")

    today = timezone.localdate()

    age = today.year - birthdate.year

    if (today.month, today.day) < (birthdate.month, birthdate.day):
        age -= 1

    if age < 18:
        raise ValidationError(
            "Вам должно быть 18 лет, чтобы создать продукт."
        )