def calculate_library_fine(days_late, daily_rate):
    if days_late < 0:
        raise ValueError("Количество дней просрочки не может быть отрицательным")

    if daily_rate <= 0:
        raise ValueError("Тариф должен быть положительным числом")

    if days_late == 0:
        return 0

    return days_late * daily_rate
