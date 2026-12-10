"""Задача 1. Правила кафе: день тижня і прийом їжі."""
from models import DAYS

LUNCH_HOURS = range(11, 16)
DINNER_HOURS = range(17, 24)

def meal_type(hour):
    """Прийом їжі за годиною: 11–15 → "обід", 17–23 → "вечеря", решта → "інше".

    >>> meal_type(12), meal_type(16), meal_type(18)
    ('обід', 'інше', 'вечеря')
    """
    if hour in LUNCH_HOURS:
        return "обід"
    if hour in DINNER_HOURS:
        return "вечеря"

    return "інше"


def day_name(timestamp):
    """Короткий день тижня з DAYS: datetime(2024, 7, 19, 18, 30) → "пт"."""
    return DAYS[timestamp.weekday()]
