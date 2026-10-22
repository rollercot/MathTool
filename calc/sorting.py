
from calc.arrays import MIN_VALUE, MAX_VALUE

METHODS = {}


#Проверка не отсортировано ли уже 
def not_in_order(a, b, descending=False):
    if descending:
        return a < b
    return a > b


#Пузырьковая
def bubble_sort(values, descending=False):
    n = len(values)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if not_in_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        if not swapped:
            break


#Выборами
def selection_sort(values, descending=False):
    n = len(values)
    for i in range(n - 1):
        best = i
        for j in range(i + 1, n):
            if not_in_order(values[best], values[j], descending):
                best = j
        values[i], values[best] = values[best], values[i]


#Вставками
def insertion_sort(values, descending=False):
    n = len(values)
    for i in range(1, n):
        current = values[i]
        j = i
        while j > 0 and not_in_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j -= 1
        values[j] = current


#Подсчетом
def counting_sort(values, descending=False):
    size = MAX_VALUE - MIN_VALUE + 1
    counters = [0] * size
    
    for val in values:
        counters[val - MIN_VALUE] += 1
        
    k = 0
    indices = range(size)
    if descending:
        indices = reversed(indices)
        
    for i in indices:
        for _ in range(counters[i]):
            values[k] = i + MIN_VALUE
            k += 1

# Словарь с сортировками
METHODS["bubble"] = bubble_sort
METHODS["selection"] = selection_sort
METHODS["insertion"] = insertion_sort
METHODS["counting"] = counting_sort