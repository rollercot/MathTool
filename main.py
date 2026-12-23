
def not_in_order(a, b, descending=False):
    if descending:
        return a < b
    return a > b


def bubble_sort(values, descending=False):
    n = len(values)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if not_in_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        print(a)
        if not swapped:
            break
a = [5,1,3,-1,2]
print(bubble_sort(a))
print(a)
