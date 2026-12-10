"""Задача 5. Звіт — словник лише з типів, які розуміє JSON."""
from collections import Counter

from models import DAYS
from stats import best_day, count_by_meal, revenue_by_day


def build_report(orders, errors):
    """Звіт за чеками й помилками. Ключі — рівно ці:

    "orders"      — кількість чеків (int)
    "skipped"     — кількість помилок (int)
    "revenue"     — сума чеків, round(..., 2)
    "average"     — середній чек, round(..., 2); 0.0, якщо чеків немає
    "best_day"    — день з найбільшим виторгом або None
    "by_day"      — {день: виторг, round(..., 2)} у порядку DAYS, лише дні з чеками
    "by_meal"     — {прийом їжі: кількість}, від більшого до меншого
    "first_order" — час першого чека, datetime.isoformat(), або None
    """
    revenue = sum(order.total_bill for order in orders)
    average = revenue / len(orders) if orders else 0.0
    revenue_by_day_orders = revenue_by_day(orders)
    best_day_orders = best_day(revenue_by_day_orders)
    by_meal_orders = count_by_meal(orders)
    first = min(order.timestamp for order in orders).isoformat() if orders else None


    return {
        "orders": len(orders),
        "skipped": len(errors),
        "revenue": revenue,
        "average": round(average, 2),
        "best_day": best_day_orders,
        "by_day": dict(sorted(revenue_by_day_orders.items(), key=lambda x: x[1], reverse=False)),
        "by_meal": dict(sorted(by_meal_orders.items(), key=lambda x: x[1], reverse=True)),
        "first_order": first
    }
