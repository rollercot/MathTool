import random


MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000

#Проверка диапазона
def check_count(count):
    if not (1 <= count <= MAX_COUNT):
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")


#Проверка границы значений
def check_bounds(low, high):
    if low < MIN_VALUE or high > MAX_VALUE:
        raise ValueError("границы выходят за пределы -100..100")
    if low > high:
        raise ValueError("нижняя граница больше верхней")


#Проверка массив на длину и диапазон
def check_array(values):
    if len(values) > MAX_COUNT:
        raise ValueError("элементов больше 1000000")
    for val in values:
        if val < MIN_VALUE or val > MAX_VALUE:
            raise ValueError("значение вне диапазона -100..100")


#Создание случайного числа
def fill(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    random.seed(seed)
    return [random.randint(low, high) for _ in range(count)]


# Двоичный поиск
def binary_search(values, target):
    left = 0
    right = len(values) - 1
    while left <= right:
        mid = (left + right) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return None

