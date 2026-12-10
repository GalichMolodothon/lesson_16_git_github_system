"""Задача 6. Збереження звіту в JSON і текст для людини."""
import json


def save_json(report, path):
    """Записує звіт у JSON: кирилиця як є (ensure_ascii=False), відступ 2."""
    print(path)
    with open(path, "w", encoding="utf-8", indent=2) as file:
        json.dump(report, file, ensure_ascii=False, indent=4)


def format_report(report):
    """Текст звіту з п'яти рядків, наприклад:

    Чеків: 4, пропущено рядків: 5
    Виторг: 3040.00 грн, середній чек: 760.00 грн
    Найкращий день: нд
    За днями: пт 860.00, сб 980.00, нд 1200.00
    За прийомом їжі: вечеря 3, обід 1

    Порожні значення (None, порожній словник) — символ "—".
    """
    print()
    print(report)

    raise NotImplementedError("задача 6: напиши format_report()")
