import pytest
from library_fine import calculate_library_fine


@pytest.mark.parametrize(
    "days_late, daily_rate, expected_fine",
    [
        pytest.param(0, 10, 0, id="no_delay_zero_fine"),
        pytest.param(1, 1, 1, id="one_day_min_rate"),
        pytest.param(5, 10, 50, id="simple_multiplication"),
        pytest.param(10, 2.5, 25.0, id="float_rate"),
    ],
)
def test_calculate_library_fine_correct_values(days_late, daily_rate, expected_fine):
    """
    Проверяет корректность расчёта штрафа при валидных входных данных.

    Критерии:
    - Штраф = количество дней * тариф;
    - При 0 днях просрочки штраф всегда 0, независимо от тарифа.
    """
    fine = calculate_library_fine(days_late, daily_rate)

    assert (
        fine == expected_fine
    ), f"Ожидался штраф {expected_fine}, но получено {fine} при days_late={days_late}, daily_rate={daily_rate}"


def test_calculate_library_fine_zero_days_separately():
    """
    Отдельная проверка граничного случая: 0 дней просрочки.
    """
    fine = calculate_library_fine(0, 15)

    assert fine == 0, f"При нулевой просрочке штраф должен быть 0, но получено {fine}"


@pytest.mark.parametrize(
    "days_late, daily_rate, expected_message_substring",
    [
        pytest.param(-1, 10, "не может быть отрицательным", id="negative_days"),
        pytest.param(-5, 1, "не может быть отрицательным", id="negative_days_large"),
        pytest.param(1, 0, "должен быть положительным", id="zero_rate"),
        pytest.param(5, 0, "должен быть положительным", id="zero_rate_second_case"),
        pytest.param(3, -5, "должен быть положительным", id="negative_rate"),
    ],
)
def test_calculate_library_fine_invalid_input_raises(days_late, daily_rate, expected_message_substring):
    """
    Проверяет обработку некорректных входных данных.

    Критерии:
    - Отрицательное количество дней просрочки вызывает ValueError с понятным текстом;
    - Нулевой или отрицательный тариф вызывает ValueError с понятным текстом.
    """
    with pytest.raises(ValueError) as exc_info:
        calculate_library_fine(days_late, daily_rate)

    message = str(exc_info.value)

    assert isinstance(
        exc_info.value, ValueError
    ), f"Должен подниматься ValueError, но поднято: {type(exc_info.value)}"

    assert expected_message_substring in message, (
        f"Сообщение об ошибке некорректно. Ожидали, что в нём будет подстрока "
        f"'{expected_message_substring}', но фактическое сообщение: '{message}'"
    )
