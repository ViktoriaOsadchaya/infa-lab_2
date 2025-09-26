import pytest

def fibonacci(n):
    """
    Функция для генерации n чисел Фибоначчи.

    Аргументы:
    n (int): количество чисел Фибоначчи для генерации

    Возвращает:
    list: список из n чисел Фибоначчи

    Классы эквивалентности:
    - n = 0: пустой список
    - n = 1: список с одним элементом [0]
    - n = 2: список с двумя элементами [0, 1]
    - n > 2: корректная последовательность Фибоначчи

    Граничные значения:
    - n = 0 (нижняя граница)
    - n = 1 (граница между пустым списком и одним элементом)
    - n = 2 (граница между одним и двумя элементами)
    - n = большие положительные числа
    """
    if not isinstance(n, int) or n < 0:
        raise ValueError("n должно быть неотрицательным целым числом")

    if n == 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    else:
        fib_sequence = [0, 1]
        for i in range(2, n):
            fib_sequence.append(fib_sequence[i - 1] + fib_sequence[i - 2])
        return fib_sequence


def bubble_sort(arr):
    """
    Функция для сортировки списка чисел методом пузырька.

    Аргументы:
    arr (list): список чисел для сортировки

    Возвращает:
    list: отсортированная копия списка

    Классы эквивалентности:
    - Пустой список
    - Список с одним элементом
    - Уже отсортированный список
    - Обратно отсортированный список
    - Список со случайным порядком элементов
    - Список с повторяющимися элементами

    Граничные значения:
    - Пустой список
    - Список с одним элементом
    - Список с двумя элементами
    - Список с одинаковыми элементами
    """
    if not isinstance(arr, list):
        raise TypeError("Входной аргумент должен быть списком")

    # Проверяем, что все элементы списка - числа
    for element in arr:
        if not isinstance(element, (int, float)):
            raise TypeError("Все элементы списка должны быть числами")

    # Создаем копию списка, чтобы не изменять оригинал
    sorted_arr = arr.copy()
    n = len(sorted_arr)

    # Если список пуст или содержит один элемент, возвращаем его
    if n <= 1:
        return sorted_arr

    # Алгоритм пузырьковой сортировки
    for i in range(n):
        # Флаг для оптимизации: если за проход не было обменов, список отсортирован
        swapped = False
        for j in range(0, n - i - 1):
            if sorted_arr[j] > sorted_arr[j + 1]:
                # Меняем элементы местами
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
                swapped = True
        # Если не было обменов, выходим досрочно
        if not swapped:
            break

    return sorted_arr


def sieve_of_eratosthenes(n):
    """
    Функция для нахождения всех простых чисел до n с помощью решета Эратосфена.

    Аргументы:
    n (int): верхняя граница для поиска простых чисел

    Возвращает:
    list: список простых чисел до n

    Классы эквивалентности:
    - n < 2: нет простых чисел (пустой список)
    - n = 2: простое число 2
    - n > 2: корректный список простых чисел

    Граничные значения:
    - n = 0, 1 (нижняя граница)
    - n = 2 (первое простое число)
    - n = 3 (второе простое число)
    - n = большие числа
    """
    if not isinstance(n, int) or n < 0:
        raise ValueError("n должно быть неотрицательным целым числом")

    if n < 2:
        return []

    # Создаем список булевых значений, изначально все True
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False  # 0 и 1 не являются простыми числами

    # Алгоритм решета Эратосфена
    for i in range(2, int(n ** 0.5) + 1):
        if is_prime[i]:
            # Помечаем все кратные i числа как не простые
            for j in range(i * i, n + 1, i):
                is_prime[j] = False

    # Собираем все простые числа
    primes = [i for i in range(2, n + 1) if is_prime[i]]
    return primes


# Unit-тесты с использованием pytest

class TestFibonacci:
    """Тесты для функции fibonacci"""

    def test_fibonacci_zero(self):
        """Тест для n = 0 (граничное значение)"""
        assert fibonacci(0) == []

    def test_fibonacci_one(self):
        """Тест для n = 1 (граничное значение)"""
        assert fibonacci(1) == [0]

    def test_fibonacci_two(self):
        """Тест для n = 2 (граничное значение)"""
        assert fibonacci(2) == [0, 1]

    def test_fibonacci_five(self):
        """Тест для n = 5 (положительное число)"""
        assert fibonacci(5) == [0, 1, 1, 2, 3]

    def test_fibonacci_ten(self):
        """Тест для n = 10 (большее положительное число)"""
        expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        assert fibonacci(10) == expected

    def test_fibonacci_negative(self):
        """Тест для отрицательного n (некорректные данные)"""
        with pytest.raises(ValueError):
            fibonacci(-1)

    def test_fibonacci_float(self):
        """Тест для нецелого n (некорректные данные)"""
        with pytest.raises(ValueError):
            fibonacci(5.5)

    def test_fibonacci_string(self):
        """Тест для строкового n (некорректные данные)"""
        with pytest.raises(ValueError):
            fibonacci("5")


class TestBubbleSort:
    """Тесты для функции bubble_sort"""

    def test_bubble_sort_empty(self):
        """Тест для пустого списка (граничное значение)"""
        assert bubble_sort([]) == []

    def test_bubble_sort_single(self):
        """Тест для списка с одним элементом (граничное значение)"""
        assert bubble_sort([5]) == [5]

    def test_bubble_sort_two(self):
        """Тест для списка с двумя элементами (граничное значение)"""
        assert bubble_sort([3, 1]) == [1, 3]

    def test_bubble_sort_sorted(self):
        """Тест для уже отсортированного списка"""
        assert bubble_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

    def test_bubble_sort_reverse(self):
        """Тест для обратно отсортированного списка"""
        assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

    def test_bubble_sort_random(self):
        """Тест для списка со случайным порядком"""
        assert bubble_sort([3, 1, 4, 1, 5, 9, 2, 6, 5]) == [1, 1, 2, 3, 4, 5, 5, 6, 9]

    def test_bubble_sort_duplicates(self):
        """Тест для списка с повторяющимися элементами"""
        assert bubble_sort([5, 2, 5, 1, 2]) == [1, 2, 2, 5, 5]

    def test_bubble_sort_float(self):
        """Тест для списка с вещественными числами"""
        assert bubble_sort([3.5, 1.2, 4.7, 2.1]) == [1.2, 2.1, 3.5, 4.7]

    def test_bubble_sort_not_list(self):
        """Тест для некорректного типа данных (не список)"""
        with pytest.raises(TypeError):
            bubble_sort("not a list")

    def test_bubble_sort_mixed_types(self):
        """Тест для списка с нечисловыми элементами"""
        with pytest.raises(TypeError):
            bubble_sort([1, 2, "three", 4])


class TestSieveOfEratosthenes:
    """Тесты для функции sieve_of_eratosthenes"""

    def test_sieve_zero(self):
        """Тест для n = 0 (граничное значение)"""
        assert sieve_of_eratosthenes(0) == []

    def test_sieve_one(self):
        """Тест для n = 1 (граничное значение)"""
        assert sieve_of_eratosthenes(1) == []

    def test_sieve_two(self):
        """Тест для n = 2 (первое простое число)"""
        assert sieve_of_eratosthenes(2) == [2]

    def test_sieve_three(self):
        """Тест для n = 3 (второе простое число)"""
        assert sieve_of_eratosthenes(3) == [2, 3]

    def test_sieve_ten(self):
        """Тест для n = 10"""
        assert sieve_of_eratosthenes(10) == [2, 3, 5, 7]

    def test_sieve_twenty(self):
        """Тест для n = 20"""
        expected = [2, 3, 5, 7, 11, 13, 17, 19]
        assert sieve_of_eratosthenes(20) == expected

    def test_sieve_negative(self):
        """Тест для отрицательного n (некорректные данные)"""
        with pytest.raises(ValueError):
            sieve_of_eratosthenes(-5)

    def test_sieve_float(self):
        """Тест для нецелого n (некорректные данные)"""
        with pytest.raises(ValueError):
            sieve_of_eratosthenes(10.5)

    def test_sieve_string(self):
        """Тест для строкового n (некорректные данные)"""
        with pytest.raises(ValueError):
            sieve_of_eratosthenes("10")


# Запуск тестов, если файл выполняется напрямую
if __name__ == "__main__":
    pytest.main([__file__, "-v"])