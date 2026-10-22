import sys
import math
import cli
import time 

from calc import equation
from calc import stats
from calc import series
from calc import integration
from calc import sorting
from calc import arrays



#Обработка команды solve
def handle_solve(args):
    if args.a is None and args.b is None and args.c is None:
        # Ни одного параметра — ввод с клавиатуры
        try:
            a = int(input("Введите A: "))
            b = int(input("Введите B: "))
            c = int(input("Введите C: "))
        except ValueError:
            raise ValueError("коэффициент не является целым числом")
    elif args.a is not None and args.b is not None and args.c is not None:
        # Все три параметра заданы — берём из args
        a, b, c = args.a, args.b, args.c
    else:
        # Задана только часть — ошибка
        raise ValueError("укажите все три коэффициента либо ни одного")

    # Проверка диапазона и решение
    equation.check_coefficients({"A": a, "B": b, "C": c})
    kind, d, roots = equation.solve(a, b, c)

    # Вывод результата
    if kind == "линейное":
        print("Уравнение линейное")
    else:
        print("Уравнение квадратное")

    if d is not None:
        print(f"D = {d}")

    if not roots:
        print("Действительных корней нет")
    elif len(roots) == 1:
        print(f"x = {roots[0]:.3f}")
    else:
        print(f"x1 = {roots[0]:.3f}")
        print(f"x2 = {roots[1]:.3f}")

    return 0


# Stats
def handle_stats(args):
    values = []

    if args.input is not None:
        # из файла - как раньше
        try:
            with open(args.input, encoding="utf-8-sig") as source:
                for line in source:
                    for word in line.split():
                        try:
                            values.append(float(word))
                        except ValueError:
                            raise ValueError(f"{word} не является числом")
        except OSError:
            raise

    else:
        print("Напишите все числа: ")
        # со стандартного ввода - через input()
        while True:
            try:
                line = input()
            except EOFError:
                break
            # Останавиливается если пустая строка
            if line.strip() == "":
                break
            for word in line.split():
                try:
                    values.append(float(word))
                except ValueError:
                    raise ValueError(f"{word} не является числом")

    stats.check_values(values)

    for label, function, form in stats.REPORT:
        value = function(values)
        if value is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{label}: {value:{form}}")

    return 0

#       Series
def handle_series(args):
    term, formula = series.FORMULAS[args.func]

    # Проверка параметров ДО вывода формулы
    if args.terms is not None:
        if not (1 <= args.terms <= series.MAX_TERMS):
            raise ValueError(
                f"количество слагаемых вне диапазона [1, {series.MAX_TERMS}], получено {args.terms}"
            )

    if args.eps is not None:
        if not (math.isfinite(args.eps) and 0 < args.eps <= series.MAX_EPS):
            raise ValueError(
                f"точность вне диапазона (0, {series.MAX_EPS}], получено {args.eps}"
            )

    # Вычисление
    if args.terms is not None:
        result = series.sum_by_terms(term, args.terms)
        n = args.terms
    elif args.eps is not None:
        result, n = series.sum_by_eps(term, args.eps)
    else:
        raise ValueError("Нужно указать либо --terms, либо --eps")

    # Вывод
    print(formula)
    print(f"Слагаемых: {n}")
    print(f"Сумма ряда: {result:.4f}")


#       Integration
def handle_integration(args):
    f, formula, low, high, closed = integration.FUNCTIONS[args.func]

    #Проверка параметров ДО вывода формулы

    if not (math.isfinite(args.start) and math.isfinite(args.to)):
        raise ValueError("пределы интегрирования должны быть конечными")

    if not (args.start < args.to):
        raise ValueError("нижний предел должен быть меньше верхнего")

    #Проверка попадания в промежуток функции без дублирования кода
    if closed:
        inside = low <= args.start <= high and low <= args.to <= high
    else:
        inside = low < args.start < high and low < args.to < high
    if not inside:
        raise ValueError("предел вне промежутка функции")

    if not (integration.MIN_STEPS <= args.steps <= integration.MAX_STEPS):
        raise ValueError("количество шагов вне диапазона")

    #Вычислениe
    result = integration.integrate(f, args.start, args.to, args.steps)

    #Вывод
    print(formula)
    print(f"Значение интеграла: {result:.4f}")


#Читаем массив с файла или клавы
def read_array(input_path):
    values = []
    if input_path is not None:
        with open(input_path, encoding="utf-8-sig") as f:
            text = f.read()
            text = text.replace(",", " ")
            for word in text.split():
                values.append(int(word))
    else:
        print("Введите числа :", file=sys.stderr)
        while True:
            try:
                line = input()
            except EOFError:
                break
            if line.strip() == "":
                break
            line = line.replace(",", " ")
            for word in line.split():
                values.append(int(word))
                
    arrays.check_array(values)
    return values


#Записываем массив в файл или на экран
def write_array(values, output_path):
    text = " ".join(str(x) for x in values)
    if output_path is not None:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print(f"Записано элементов: {len(values)} в файл {output_path}")
    else:
        print(text)


def handle_fill(args):
    arrays.check_count(args.count)
    arrays.check_bounds(args.min, args.max)
    
    values = arrays.fill(args.count, args.min, args.max, args.seed)
    write_array(values, args.output)
    return 0

def handle_sort(args):
    values = read_array(args.input)
    
    method = sorting.METHODS[args.method]
    descending = (args.order == "desc")
    
    start = time.perf_counter()
    method(values, descending)
    end = time.perf_counter()
    
    print(f"Время операции sort ({args.method}): {end - start:.6f} с", file=sys.stderr)
    
    write_array(values, args.output)
    print("Массив отсортирован.")
    return 0

def handle_search(args):
    if abs(args.value) > arrays.MAX_SEARCH:
        raise ValueError(f"искомое число по модулю больше {arrays.MAX_SEARCH}")
        
    values = read_array(args.input)
    
    for i in range(len(values) - 1):
        if values[i] > values[i + 1]:
            raise ValueError("массив не упорядочен по возрастанию")
            
    index = arrays.binary_search(values, args.value)
    
    if index is None:
        print(f"Значение {args.value} не найдено.")
        return 1
        
    print(f"Значение {args.value} имеет элемент с индексом {index + 1}.")
    return 0


#Численное интегрирование
def handle_integrate(args):
    f, formula, low, high, closed = integration.FUNCTIONS[args.func]

    # Проверка параметров ДО вывода формулы
    if not (math.isfinite(args.start) and math.isfinite(args.to)):
        raise ValueError("пределы интегрирования должны быть конечными")

    if not (args.start < args.to):
        raise ValueError("нижний предел должен быть меньше верхнего")

    # Проверка попадания в промежуток функции
    if closed:
        inside = low <= args.start <= high and low <= args.to <= high
    else:
        inside = low < args.start < high and low < args.to < high
    if not inside:
        raise ValueError("предел вне промежутка функции")

    if not (integration.MIN_STEPS <= args.steps <= integration.MAX_STEPS):
        raise ValueError("количество шагов вне диапазона")

    # Вычисление
    result = integration.integrate(f, args.start, args.to, args.steps)

    # Вывод
    print(formula)
    print(f"Значение интеграла: {result:.4f}")

    return 0

HANDLERS = {
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
    "fill": handle_fill,
    "sort": handle_sort,
    "search": handle_search,
}


#Разбор параметров и выбор обработчика
def main(argv):
    parser = cli.build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    try:
        return HANDLERS[args.command](args)
    except (ValueError, OSError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))