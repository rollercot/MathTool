from calc import series
from calc import integration
import argparse


#Разбор параметров командной строки
def build_parser():
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="mathtool - программа для расчета уравнений и числовых последовательностей",
        allow_abbrev=False,
    )
    sub = parser.add_subparsers(dest="command")

    #               solve
    p = sub.add_parser("solve", help="Решение уравнения A*x^2 + B*x + C = 0", allow_abbrev=False)
    p.add_argument("-a", type=int, help="Коэффициент A")
    p.add_argument("-b", type=int, help="Коэффициент B")
    p.add_argument("-c", type=int, help="Коэффициент C")

    #               stats
    p = sub.add_parser("stats", help="Показатели последовательности", allow_abbrev=False)
    p.add_argument("--input", type=str, help="Имя файла с числами")

    #               series
    p = sub.add_parser("series", help="Сумма ряда", allow_abbrev=False)
    p.add_argument("--func", type=str, required=True,choices=sorted(series.FORMULAS),help="Имя ряда")
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--terms", type=int, help="Количество слагаемых")
    group.add_argument("--eps", type=float, help="Точность")

    #               inregrate
    p = sub.add_parser("integrate", help="Численное интегрирование", allow_abbrev=False)
    p.add_argument("--func", type=str, required=True,choices=sorted(integration.FUNCTIONS),help="Имя функции")
    p.add_argument("--from", dest="start", type=float, required=True, help="Нижний предел")
    p.add_argument("--to", type=float, required=True, help="Верхний предел")
    p.add_argument("--steps", type=int, required=True, help="Число шагов")

    #fill
    p = sub.add_parser("fill", help="Генерация случайных чисел", allow_abbrev=False)
    p.add_argument("-c", "--count", type=int, required=True, help="Количество элементов")
    p.add_argument("--min", type=int, default=-100, help="Нижняя граница")
    p.add_argument("--max", type=int, default=100, help="Верхняя граница")
    p.add_argument("--seed", type=int, help="Начальное значение генератора")
    p.add_argument("-o", "--output", type=str, help="Файл для сохранения")

    #sort
    p = sub.add_parser("sort", help="Сортировка массива", allow_abbrev=False)
    p.add_argument("-m", "--method", type=str, required=True,choices=["bubble", "selection", "insertion", "counting"], help="Метод")
    p.add_argument("--order", type=str, choices=["asc", "desc"], default="asc", help="Направление")
    p.add_argument("-i", "--input", type=str, help="Файл с массивом")
    p.add_argument("-o", "--output", type=str, help="Файл для результата")

    #search 
    p = sub.add_parser("search", help="Двоичный поиск", allow_abbrev=False)
    p.add_argument("-v", "--value", type=int, required=True, help="Искомое число")
    p.add_argument("-i", "--input", type=str, help="Файл с массивом")

    return parser