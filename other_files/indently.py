# def analyse_text(text: str) -> dict[str, str | float | list[str]]:
#     return {'words': (words := text.split()),
#             'word_count': (word_count := len(words)),
#             'avg_word_length': round(len(words) / word_count)}
#
#
# big_number: int = 1000000000
# bin_float: float = 1000.00000
# # print(f'{big_number:_}')
# # print(f'{bin_float:_}')
#
#
# from typing import Self
#
#
# class Matrix:
#     def __init__(self, data: list[list[float]]) -> None:
#         self.data = data
#
#     def __matmul__(self, other: Self) -> str:
#         return f'{self.data} @ {other.data}'
#
#
# A: Matrix = Matrix([[1, 2], [3, 4]])
# B: Matrix = Matrix([[5, 6], [7, 8]])
#
# # print(A @ B )
#
#
# class Matrix:
#     def __init__(self, data):
#         self.data = data
#
#     def __matmul__(self, other):
#         # Пример простой реализации матричного умножения
#         result = [[sum(a * b for a, b in zip(row, col))
#                    for col in zip(*other.data)]
#                   for row in self.data]
#         return Matrix(result)
#
#     def __repr__(self):
#         return f"{self.data}"
#
#
# # Использование
# a = Matrix([[1, 2], [3, 4]])
# b = Matrix([[5, 6], [7, 8]])
#
# C = A @ B  # Вызовется __matmul__
#
# from datetime import datetime
#
#
# @lambda func: func()
# def programing_start_time() -> str:
#     now: datetime = datetime.now()
#     return f'{now:%c}'
# ########################################################################
#
#
# def vowels(text):
#     return sum(char.lower() in 'aeiouAEIOU' for char in text)
#
#
# def counts_vowels(text: str) -> int:
#     """
#     Counts the total vowels of any given test.
#
#     :param text: the text to count the vowels in.
#     :return: the total vowel counts as an integer.
#     """
#     if not isinstance(text, str):
#         raise TypeError(f'Please only use strings, {type(text)} is not valid type')
#
#     vowel_counts: int = 0
#     for char in text:
#         if char in 'aeiouAEIOU':
#             vowel_counts += 1
#     return vowel_counts
#
#
# def main() -> None:
#     text: str = 'I shower with a cowboy hat so my sunglasses don\'t get wet'
#     print(vowels(text))
#     print(counts_vowels(10))
#
#
# ##############################################
#
# from typing import Callable, Iterator
# from itertools import starmap
# import numpy as np
#
#
# data: list[tuple[str, int]] = [('Bob', 3), ('X', 5), ('Python', 2)]
# sm: Iterator[str] = starmap(lambda s, n: s * n, data)
#
#
# (lambda s: print(f'{(s * 3).capitalize()}!!!'))('Yo')


# from itertools import count, cycle, repeat
# import numpy as np

#
# count1: count = count()
# count2: count = count(5, 2)
# count3: count = count(0.0, -0.5)
#
#
# for i in np.arange(100):
#     print(f'count3: {next(count3)}')
