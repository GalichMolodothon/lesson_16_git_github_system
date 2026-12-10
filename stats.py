"""Задача 4. Підрахунки за днями і прийомами їжі."""
from rules import day_name, meal_type


def revenue_by_day(orders):
    """Виторг за днями тижня: {"пт": 860.0, ...}. Лише дні, у які були чеки."""
    revenue_by_day = {}
    for order in orders:
        revenue_by_day[day_name(order.timestamp)] = round(revenue_by_day.get(day_name(order.timestamp), 0) + order.total_bill, 2)

    return revenue_by_day


def best_day(revenue):
    """День з найбільшим виторгом; для порожнього словника — None."""
    best_day = None
    for day, amount in revenue.items():
        if best_day is None or amount > revenue[best_day]:
            best_day = day

    return best_day


def count_by_meal(orders):
    """Кількість чеків за прийомом їжі: {"вечеря": 3, "обід": 1}."""
    meal_count = {}
    for order in orders:
        meal_count[meal_type(order.timestamp.hour)] = meal_count.get(meal_type(order.timestamp.hour), 0) + 1

    return meal_count