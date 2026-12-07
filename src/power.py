def fast_power(target: int, power: int ) -> int:
    '''Функция быстрового возведения в степень'''
    result = 1
    if isinstance(target, int) != 1 or isinstance(power, int) != 1:
        raise ValueError('Число или показатель не верно записано')
    if power < 0:
        raise ValueError('Показатель должен быть неотрицательным')
    for i in bin(power)[2:]:
        result = result ** 2
        if i == '1':
            result = result * target
    return result

def fast_power_recur(target: int, power: int) -> int:
    '''Функция быстрого возведения в степень через рекурентность'''
    if isinstance(target, int) != 1 or isinstance(power, int) != 1:
            raise ValueError('Число или показатель не верно записано')
    if power < 0:
        raise ValueError('Показатель должен быть неотрицательным')
    if power == 0:
        return 1
    step = fast_power_recur(target, power//2)
    recur = step * step
    if power % 2 == 1:
        recur = recur * target
    return recur