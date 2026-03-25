import numpy as np
import time


sort_list = list()
for i in range(10000):
    sort_list.append(np.random.randint(1000))


class Sorted:

    def bubble_sort(self, n: list[int]) -> None:

        for i in range(len(n)):
            for j in range(len(n) - i - 1):
                if n[j] > n[j + 1]:
                    n[j], n[j + 1] = n[j + 1], n[j]
        print(n)

    def selection_sort(self, n: list[int]) -> None:

        for scan_index in range(len(n)):
            min_index = scan_index
            for complex_index in range(scan_index + 1, len(n)):
                if n[complex_index] < n[min_index]:
                    min_index = complex_index
            if min_index != scan_index:
                n[scan_index], n[min_index] = n[min_index], n[scan_index]

        print(n)

    def insertion_sort(self, n: list[int]) -> None:

        for scan_index in range(len(n)):
            min_index = scan_index
            tmp = n[scan_index]
            while min_index > 0 and tmp < n[min_index - 1]:
                n[min_index] = n[min_index - 1]
                min_index -= 1

            n[min_index] = tmp

        print(n)


class QuickSorter:
    def partition(self, n: list[int], low: int, high: int) -> int:
        # В вашем коде в аннотации было 'int | list[int]', но фактически
        # функция возвращает только int, что соответствует стандартной
        # реализации Хоара. Изменено на 'int' для точности.
        pivot = n[(low + high) // 2]
        i = low - 1
        j = high + 1
        while True:
            i += 1
            while n[i] < pivot:
                i += 1

            j -= 1
            while n[j] > pivot:
                j -= 1

            if i >= j:
                return j  # Возвращаем индекс разделения

            # Обмен элементов
            n[i], n[j] = n[j], n[i]

    def quick_sort(self, n: list[int]) -> None:
        """
        Основной метод для запуска быстрой сортировки.
        Сортирует список 'n' на месте (in-place).
        """
        def _quick_sort(items: list[int], low: int, high: int) -> None:
            if low < high:
                # split_index - это индекс, разделяющий подмассивы
                split_index = self.partition(items, low, high)
                # Сортировка левой части (включая split_index)
                _quick_sort(items, low, split_index)
                # Сортировка правой части (после split_index)
                _quick_sort(items, split_index + 1, high)

        # Начальный вызов рекурсивной функции для всего списка
        _quick_sort(n, 0, len(n) - 1)





