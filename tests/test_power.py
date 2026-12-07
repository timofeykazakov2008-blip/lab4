from collections.abc import Callable

import pytest

from src.power import fast_power, fast_power_recur


@pytest.mark.parametrize('power_function', [fast_power, fast_power_recur])
@pytest.mark.parametrize(
    'target, power, res',
    [
        (2, 0, 1),
        (0, 0, 1),
        (0, 5, 0),
        (7, 1, 7),
        (3, 5, 243),
        (2, 10, 1024),
        (2, 13, 8192),
        (-2, 3, -8),
        (-2, 4, 16),
        (1, 100, 1),
    ]
)
def test_power_result(power_function: Callable[[int, int], int], target: int, power: int, res: int) -> None:
    '''Проверяет известные результаты обеих реализаций степени'''
    assert power_function(target, power) == res

@pytest.mark.parametrize('power_function', [fast_power, fast_power_recur])
@pytest.mark.parametrize('power', [-1, -5])
def test_power_negative_exponent(power_function: Callable[[int, int], int],power: int) -> None:
    '''Проверяет отклонение отрицательного показателя обеими реализациями'''
    with pytest.raises(ValueError):
        power_function(2, power)

@pytest.mark.parametrize('power_function', [fast_power, fast_power_recur])
@pytest.mark.parametrize(
    'target, power',
    [
        ('2', 3),
        (2.5, 3),
        (None, 3),
        (2, '3'),
        (2, None),
    ]
)
def test_power_invalid_types(power_function: Callable[[int, int], int],target: object,power: object) -> None:
    '''Проверяет ValueError в степенях'''
    with pytest.raises(ValueError):
        power_function(target, power)  # type: ignore[arg-type]