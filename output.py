"""Задача 6. Збереження звіту в JSON і текст для людини."""
import json


def save_json(report, path):
    """Записує звіт у JSON: кирилиця як є (ensure_ascii=False), відступ 2."""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(report, file, ensure_ascii=False, indent=2)


def format_report(report):
    """Текст звіту з п'яти рядків, наприклад:

    Чеків: 4, пропущено рядків: 5
    Виторг: 3040.00 грн, середній чек: 760.00 грн
    Найкращий день: нд
    За днями: пт 860.00, сб 980.00, нд 1200.00
    За прийомом їжі: вечеря 3, обід 1

    Порожні значення (None, порожній словник) — символ "—".
    """
    by_day = report.get("by_day") or {}
    by_meal = report.get("by_meal") or {}
    best_day = report.get("best_day")
    best_day_str = "—" if best_day is None else best_day

    formatted_by_day = (
            ", ".join(f"{day} {amount:.2f}" for day, amount in by_day.items()) or "—"
    )
    formatted_by_meal = (
            ", ".join(f"{meal} {count}" for meal, count in by_meal.items()) or "—"
    )

    return (
        f"Чеків: {report['orders']}, пропущено рядків: {report['skipped']}\n"
        f"Виторг: {report['revenue']:.2f} грн, середній чек: {report['average']:.2f} грн\n"
        f"Найкращий день: {best_day_str}\n"
        f"За днями: {formatted_by_day}\n"
        f"За прийомом їжі: {formatted_by_meal}"
    )
