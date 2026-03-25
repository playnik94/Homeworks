
######################################################
# class Solutions:
#     def run(self, nums):
#
#         s = 0
#         run = []
#
#         for num in nums:
#             s += num
#             run.append(s)
#         return print(run)
#
#
# s = Solutions()
# s.run([1, 2, 3, 4, 5, 6])


# def solve(n):
#     a = []
#     for i, j in zip(n, n):
#         i += j
#         a.append(i)
#
#     return print(a)
#
# solve([1, 2, 3, 4, 5, 6])
#######################################################

# def so(n):
#     return sum([i + j for i, j in zip(n, n[1:])])
#
#
# print(so([1, 2, 3, 4, 5, 6]))
######################################################

# class Solution:
#
#     def thirdMax(self, nums: list[int]) -> int:
#
#         max1, max2, max3 = float(), float(), float()
#
#         for num in nums:
#             if num > max1:
#                 max1, max2, max3 = num , max1, max2
#             elif max1 > num > max2:
#                 max2, max3 = num, max2
#             elif max2 > num > max3:
#                 max3 = num
#
#         if max3 != float():
#             return max3
#         else:
#             return max1
#
#
# s = Solution()
# print(s.thirdMax([10, 4, 6]))
##################################################

# b = [3, 4, 2, 6]
#
# for B in range(2):
#     b.remove(max(b))
#
# print(max(b))
##################################################



######################################################
# class Solutions:
#     def run(self, nums):
#
#         s = 0
#         run = []
#
#         for num in nums:
#             s += num
#             run.append(s)
#         return print(run)
#
#
# s = Solutions()
# s.run([1, 2, 3, 4, 5, 6])


# def solve(n):
#     a = []
#     for i, j in zip(n, n):
#         i += j
#         a.append(i)
#
#     return print(a)
#
# solve([1, 2, 3, 4, 5, 6])
#######################################################

# def so(n):
#     return sum([i + j for i, j in zip(n, n[1:])])
#
#
# print(so([1, 2, 3, 4, 5, 6]))
######################################################

# a = list(range(0,20))
# a.append(2)
#
#
# class Solution:
#
#     def solve(self, n):
#         num1 = []
#         num2 = []
#         for i in n:
#             if i not in num1:
#                 num1.append(i)
#             else:
#                 num2.append(i)
#         return num2
#
#
# S = Solution()
# print(S.solve(a))
#######################################################

# import numpy as np
# import math
#
# print("Введите коэффициенты для уравнения")
# print("ax^2 + bx + c = 0:")
# a = float(input("a = "))
# b = float(input("b = "))
# c = float(input("c = "))
#
# discr = b ** 2 - 4 * a * c
# print("Дискриминант D = %.2f" % discr)
# print(f"Корень квадратный: {np.sqrt(discr)}")
#
#
# if discr > 0:
#     x1 = (-b + math.sqrt(discr)) / (2 * a)
#     x2 = (-b - math.sqrt(discr)) / (2 * a)
#     print("x1 = %.2f \nx2 = %.2f" % (x1, x2))
# elif discr == 0:
#     x = -b / (2 * a)
#     print("x = %.2f" % x)
# else:
#     print('Корня нет')
