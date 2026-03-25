# Каждое слово перевернуто
# nick = ('@qw, rty@fge, wgrere, ggbtw@@')
#
#
# def reversed_str(string):
#     split_str = string.split(',')
#     chage_side = [s[::-1] for s in split_str]
#     return ''.join(chage_side)
#
# print(reversed_str(nick))
#
#
# перевод минуты в часы
#
# x = [202, 140, 900, 300, 760, 90, 340, 10]
# def hours(t):
#     hours = [h // 60 % 24 for h in t]
#     minutes = [m % 60 for m in t]
#     for h, m in zip(hours, minutes):
#         print(f'{h}: часов {float(m)}: минут')
#     return ''
# print(hours(x))
#
# Получить False
# def if_chuck_says_so():
#     return 'Chuck' > 'Bruce'
# print(if_chuck_says_so())


# Fact = [14,25,16,17,18,19,20,21,22,23,24,25]
#
#
# def Factorial_find(n):
#     if n > 1:
#         x = Factorial_find(n - 1) * n
#     else:
#         return 1
#     return x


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

#
# if __name__ == '__main__':
#     name1, name2 = 'Luigi', 'Mario'
#
#     if name := name1 or name2:
#         print(name)
#         print('Success')
#     else:
#         print('Is not found...')
##################################################


# "one (two (three) four)"  ==  "one (ruof (three) owt)"
# def solve(string):
#
#     for i, s in enumerate(string):
#         if string[i] == '(':
#             print(s)
#
#         # a = ''.join(string[string.index('('):] + string[:string[::-1].index(')')])
#         # b = ''.join(string[:string.index('(')] + a[::-1]).replace(')', '(')
#
#
# print(solve("one (two (three) four)"))


# def solved(s, n):
#     while n:
#
#         a = []
#         b = []
#         for i in range(0, len(s), 2):
#             a.append(s[i])
#
#         for j in range(1, len(s), 2):
#             b.append(s[j])
#
#         return ''.join(a + b)
#
#
# print(solved('qetuowryi', 2))
# print(solved("Such Wow!", 2))


# solve python task


###################### define same integers ################
# def main(x, k):

#     b = list()
#     c = list()

#     for i in x:
#         if i not in b:
#             b.append(i)
#         else:
#             c.append(i)


#     return print(c[0:k])


# main([1, 1, 2, 3, 3, 4, 4, 5, 6, 7, 7, 8, 9, 9] , 3)

# from collections import Counter

# class Solution:
#     def topFrequents(self, nums, k):
#         n = len(nums)
#         counter = Counter(nums)
#         buckets = [0] * (n + 1)


#         for num, freq in counter.items():
#             if buckets[freq] == 0:
#                 buckets[freq] = [num]
#             else:
#                 buckets[freq].append(num)

#         ret = []
#         for i in range(n, 0, -1):
#             if buckets[i] != 0:
#                 ret.extend(buckets[i])
#             if len(ret) == k:
#                 return print(ret)


# s = Solution()
# s.topFrequents([1,2,3,4,4,5,6,7,8,9,9,7], 3)

##################################################################

# class Solution:
#     def strStr(self, haystack, needle):
#         n = len(haystack)
#         m = len(needle)

#         for i in range(n):
#             j = 0
#             for k in range(i, n):
#                 if haystack[k] == needle[j]:
#                     j += 1
#                 else:
#                     break
#                 if j == m:
#                     return i

#         return -1

# s = Solution()
# print(s.strStr('Sabs', 'Sabsad'))

#################################################################

# import random

# a = list(range(0, 25))

# class Solution:

#     def solve(n, m, c):
#         a = []
#         for i in range(n):
#             a.append(c * m)
#         return a

#     def solve2(N, M, C):
#         return [[N for x in range(M)] for j in range(M)]

# S = Solution
# print(S.solve(5, 5, [5]))


# a = [ [ 5  for x  in range(5) ] for j  in range(5)]
# print(a)

######
# a = [[0] * 5 for x in range(5)]
# a[0][0] = 4
# print(a)
#####

####
# def solve(num, n, m, indx1, indx2, new=0):
#     a = [[num] * n for x in range(m)]
#     a[indx1][indx2] = new
#     return a

# print(solve(0, 5, 5, 0, 2, 4))
####
####################################################

# import random

# def solve(n):
#     random.seed(1)
#     a = [[random.randint(1, 9) for x in range(n)] for x in range(n)]
#     for i in a:
#         print(i)

#     b = [a[i][j] for i in range(n) for j in range(n) if i==j]
#     print()
#     print(f'b: {b}')
#     c = [a[y][2] for y in range(n)]
#     print(f'c: {c}')
#     print()
#     d = [a[1][x] for x in range(n)]
#     print(f'd: {d}')
#     print()
#     a = a[::-1].copy()
#     e = [a[j][i] for i in range(n) for j in range(n) if j == i]
#     print(f'e: {e}')
#     f = [[i * j for i in range(1, n+1)] for j in range(1, n+1)]
#     print(f)
# print(solve(3))

############################
# Разрезать середину списка назад
#
# def reverse_middle(lst):
#     if len(lst)% 2 == 0:
#         return lst[len(lst) // 2 - 1:len(lst) // 2 + 1][::-1]
#     else:
#         return lst[len(lst) // 2 - 1:len(lst) // 2 + 2][::-1]
#
#
# print(reverse_middle([508, 0.22, 801, 0.58, 0.63, 528, 0.01, 263, 959, 86, 602, 679, 993, 245, 443, 351, 0.49]))
#####################################

#######
# Кому это нравится?

# def likes(names):
#     if names == []:
#         return "no one likes this"
#     if len(names) == 1:
#         return ''.join(names[0] + ' likes this')
#     if len(names) == 2:
#         return ''.join(names[0] + ' and ' + names[1] + ' like this')
#     if len(names) == 3:
#         return ''.join(names[0] + ', ' + names[1] + ' and ' + names[2] + ' like this')
#     if len(names) > 3:
#         return ''.join(names[0] + ', ' + names[1] + ' and ' + str(len(names[2:]))+ ' others ike this')
#
#
# print(likes(['Brian J. Mason', 'Sylvie', 'Sylia Stingray', 'Anri', 'Leon McNichol']))

# def likes(names):
#     n = len(names)
#     return {
#         0: 'no one likes this',
#         1: '{} likes this',
#         2: '{} and {} like this',
#         3: '{}, {} and {} like this',
#         4: '{}, {} and {others} others like this'
#     }[min(4, n)].format(*names[:3], others=n-2)
#
#
# print(likes(['Brian J. Mason', 'Sylvie', 'Sylia Stingray', 'Anri', 'Leon McNichol']))

############################################

#
# names = ['Brian J. Mason', 'Sylvie', 'Sylia Stingray', 'Anri', 'Leon McNichol']
# n = len(names)
#
# a = {   0: 'no one likes this',
#         1: '{} likes this',
#         2: '{} and {} like this',
#         3: '{}, {} and {} like this',
#         4: '{}, {} and {others} others like this'
#     }[min(4, n)].format(*names[:3], others=n-2)

######################################################
# fib = lambda n: fib(n - 1) + fib(n - 2) if n > 2 else 1
#
# print(fib(5))


# class List:
#     def __init__(self, type):
#         self.type = type
#         self.items = []
#         self.count = 0
#
#     def add(self, item):
#         if type(item) != self.type:
#             item_type = "str" if self.type == str else "int" if self.type == int else "float"
#
#             return "This item is not of type: %s" % (item_type)
#
#         self.items += [item]
#         self.count += 1
#
#         return print(self.items)
#
#     def counts(self):
#         return print(self.count)
#
#
# l = List(int)
# l.add(2)
# l.add(4)
# l.counts()


#
# def week_start_date(nt):
#     d= []
#     m = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
#     for i, v in enumerate(m):
#         if v in nt:
#             d.append(int(nt[-4:]))
#             d.append(int(i))
#             d.append(int(nt[:2]))
#             return d
#
#
# def week_end_date(dt):
#     m = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
#     for i, v in enumerate(m):
#         if v in dt:
#             d = ''.join(dt[-4:] + ',' + str(i + 1) + ',' + dt[:2])
#             return d
#
#
# print(week_start_date('25-Jan-2016'))
# print(week_end_date('13-May-1954'))


# def start_week(data):
#     y, d = int(data[-4:]), int(data[:2])
#     m = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
#     for i, m in enumerate(m):
#         if m in data:
#             return y, i+1, d
#
#
# print(start_week('25-Jan-2016'))


# employees = ['Nikita', 'Vlad', 'Viktor', 'Natalia', 'Stas', 'Misha', 'Ivan', 'Misha', 'Vlad']
# count = {employee: employees.count(employee) for employee in employees }
# print(count)
# from collections import Counter
# co = Counter(employees)
# print(co)
#
##################################################


# def find_min(nums):
#     n = len(nums)
#     l = 0
#     r = n - 1
#
#     while l < r:
#         m = (l + r) // 2
#
#         if nums[m] > nums[r]:
#
#             l = m + 1
#         else:
#             r = m
#     return nums[l]
#
#
# print(find_min(a))
# a = [4, 5, 6, 2, 3, 6, 7, 8, 9, 10]
#
#
# def solved(nums):
#     n = len(nums) - 1
#     r = 0
#
#     while r <= n:
#         m = 0
#         m += 1
#         if nums[r] < nums[n]:
# print(solved(a))
###############################################################
# def sum_array(a):
#     c = 0
#     for i in a:
#         c += i
#     return c
#
#
# print(sum_array([4, 5, 6]))
##############################################################

# def count_by(x, n):
#     if x == 1:
#         return list(range(x, n + 1))
#     else:
#         return list(range(x, x * n + 1, x))
#
#
# print(count_by(50, 5))

############################################################

# def histogram(results):
#     a = '#'
#     b = ''
#     for index, num in zip(list(range(6, 0, -1)), results[::-1]):
#         print(f'{index}|{a * num} {b if num == 0 else num}')
#
#     return b
#
#
# print(histogram([9, 3, 16, 12, 13, 5]))
############################################################

# def histogram(results):
#     a = '#'
#     b = '\n'
#     return ''.join(str(i) + '|' + a * num + ('' if num == 0 else ' ') + (b if num == 0 else str(num) + '\n') for i, num in zip(range(6, 0, -1), results[::-1]))
#
#
# print(histogram([13, 1, 2, 12, 16, 0]))

# def histogram(results):
#     return ''.join(str(i) + '|' + '#' * num + ('\n' if num == 0 else ' ' + str(num) + ' \n') for i, num in zip(range(6, 0, -1), results[::-1]))
#
#
# print(histogram([12, 4, 10, 8, 13, 9]))


# def cog_RPM(cogs, n):
#     return [0, 0]
#
# print(cog_RPM([100, 50, 25]))

# def find_num(nums):
#     mid = len(nums) // 2
#     left = 0
#     right = len(nums) - 1
#     find = 0
#     mid = len(nums) // 2 - 1
#
#     for i in nums:
#         if nums[find] < nums[mid]:
#             find = (1 + left)
#         else:
#             left += 1
#
#         return nums[find]
#
#
# print(find_num([4, 5, 7, 8, 9, 10, 5, 6, 1]))
#
#
# a = [7,6,3,9]
#
###################################################################
# def solve(nums):
#     s = 0
#     run = []
#
#     for num in nums:
#         s += num
#         run.append(s)
#     return print(run)
#
#
# solve([1,2,3])
###################################################################

# x = ['a', 'b', 'c', 'd', 'e', 'f', 'a', 'e', 'f', 'g', 'h', 'l', 'm', 'n']


# def long_substring(s):
#
#     ans = 0
#
#     for left in range(len(s)):
#
#         for right in range(left, len(s)):
#             is_accept = True
#             char_set = set()
#
#             for i in range(left, right + 1):
#                 if s[i] in char_set:
#                     is_accept = False
#                     break
#
#                 char_set.add(s[i])
#
#             if is_accept and ans < right - left + 1:
#                 ans = right - left + 1
#
#     return ans
#
#
# print(long_substring(x))
###################################################################
# Исправьте ошибки программы распознавания символов
#
# def correct(s):
#     rep = {'5': 'S', '0': 'O', '1': 'I'}
#
#     for i in range(len(s)):
#         if s[i] in rep.keys():
#             s = s.replace(s[i], rep.get(s[i]))
#
#     return s
#
#
# print(correct("L0ND0N"))

# def correct(string):
#     return string.translate(str.maketrans("5O1", "SOI"))
#
#
# print(correct('L0ND0N'))
###########################################################################

# def other_angle(a, b):
#     return 180 - (a + b)
#
# print(other_angle(30, 60))

############################################################################


# def solution(text, ending):
#
#     if text[-len(ending):] == ending:
#         return True
#     else:
#         return False
#
#
# print(solution("samur", "ai" ))
#
# def solution(string, ending):
#     return string.endswith(ending)
#
#
# print(solution("samur", "ai" ))
#################################################################

# def to_jaden_case(string):
#     s = string.lower()
#     a = s.find("'")
#
#     if "'" in s:
#         return s[:a].title()+s[a]+string[a+1]+s[a+3:].title()
#     else:
#         return s.title()
#
#
# print(("Trees Are Never Sad Look At Them Every Once In Awhile They're Quite Beautiful."))


# def to_jaden_case(string):
#     a = string.find("'")
#     return string[:a].title()+string[a]+string[a+1]+string[a+2:].title()
###################################################################################################
# def disemvowel(string_):
#
#     vowels = "aeiouAEIOU"
#
#     return ''.join('' if i in vowels else i for i in string_)
#
#
# print(("This website is for losers LOL!"))

# def disemvowel(s):
#     for i in "aeiouAEIOU":
#         s = s.replace(i,'')
#     return s
#
#
# print(('This website is suck LOL'))
########################################################################
# def update_light(current):
#
#     return {"green": "yellow", "yellow": "red", "red": "green"}.get(current)
#
#
# (('yellow'))
#########################################################################

# def first_non_consecutive(arr):
#     return next((j for i, j in zip(arr, arr[1:]) if i + 1 != j), None)
#
#
# def first_non_consecutive(arr):
#
#     for i, j in zip(arr, arr[1:]):
#         if abs(i - j) == 2:
#             return j
#     else:
#         return None
#
# def first_non_consecutive(arr):
#
#     for i, x in enumerate(arr, arr[0]):
#         print(i, x)
#
# [1,2,3,4,6,7,8])
#
##########################################################################

# def get():
#     for i in range(0, 10):
#         a = range(i, 11)
#         yield sum(a) / len(a)
#
#
# a = get()
# print(list(a))

# class Fibo:
#
#     def __iter__(self):
#         self.curent = 0
#         self.next = 1
#
#         return self
#
#     def __next__(self):
#         tmp = self.next
#         self.next += self.curent
#         self.curent = tmp
#         return tmp
#
#
# for i in Fibo():
#     print(i)
#     if i > 100:
#         break
#
#
#
#
#############################################################
# def fibo():
#     corent = 0
#     next = 1
#     while corent <= 100:
#         tmp = next
#         next += corent
#         corent = tmp
#         yield tmp
#
#
#

#################################################################################################
# def sum_of_n(n):
#     tem1 = []
#     nex = []
#     if n < 0:
#         minus = n - 1
#         for i in range(0, minus, -1):
#             tem1.append(i)
#             minus - 1
#             nex.append(sum(tem1))
#
#         return nex
#
#     else:
#
#         tmp2 = n+1
#         a = []
#         b = []
#         for i in range(tmp2):
#             a.append(i)
#             tmp2 - 1
#             b.append(sum(a))
#         return b
#
#
# def sum_of_n(n):
#
#     tmp1 = n-1
#     tmp2 = n+1
#     a = []
#     b = []
#     for i in range(tmp2) or range(0, tmp1, -1):
#         a.append(i)
#         tmp2 + 1
#         tmp2 - 1
#         b.append(sum(a))
#     return b

# def sum_of_n(n):
#     return [(-1 if n < 0 else 1) * sum(range(i+1)) for i in range(abs(n)+1)]
#
##################################################################################
#
# def transpose_matrix(matrix):
#     a = [[[] for i in range(len(matrix))] for i in range(len(matrix[0]))]
#
#     for i in range(len(matrix[0])):
#         for j in range(len(matrix)):
#             a[i][j] = matrix[j][i]
#
#     return a[::-1]
#
# def transpose(matrix):
#
#     return list(map(list, zip(*matrix)))
#
# ([[-1, 4, 5], [2, 3, 4]]))
##############################################################################
# import numpy as np
# def rotate_matrix(arr):
#     return np.rot90(arr).tolist()

# def rotate_matrix(arr):
#     return [*map(list, zip(*(row[::-1] for row in arr)))]
#
#
#############################################################################

# def find_it(seq):
#     doubles = dict()
#     for i in seq:
#         if i not in doubles:
#             doubles[i] = 1
#         else:
#             doubles[i] += 1
#
#     for k, v in doubles.items():
#         if v % 2 != 0:
#             return k
#
#############[20,1,-1,2,-2,3,3,5,5,1,2,4,20,4,-1,-2,5]))

#
# def find(seq):
#     return [i for i in seq if seq.count(i) % 2][0]
############################################################################
# def div_con(x):
#     a = []
#     b = []
#     for i in x:
#         if not isinstance(i, str):
#             a.append(i)
#         else:
#             b.append(int(i))
#
#     return sum(a) - sum(b)


# ([9, 3, '7', '3'])

#
# def div_con(lst):
#     return sum(n if isinstance(n, int) else -int(n) for n in lst)
###############################################################################
# def reverse_words(text):
#     return ' '.join(i[::-1] for i in text.split(' '))
#
# ('he quick brown fox jumps over the lazy dog.'))
#############################################################################

# def locker_run(lockers):
#     a = [n*n <= lockers for n in range(1, lockers)].count(True)
#     return [n*n for n in range(1, lockers)][:a]
# 81

##############################################################
#
# def get_middle(s):
#     if len(s) <= 2:
#         return s
#     if (len(s)-1) % 2 == 0:
#         a = len(s) // 2
#         return s[a:-a]
#     else:
#         v = (len(s)-1) // 2
#         return s[v:-v]
#
# def get_middle(s):
#     index, odd = divmod(len(s), 2)
#     return s[index] if odd else s[index - 1:index + 1]
#
# 'middle'
############################################################
#
#
# def word_search(query, seq):
#     return [x for x in seq if query.lower() in x.lower()] or ["None"]
#
#
# def word_search(query, seq):
#
#     a = []
#     for i in seq:
#         if query.lower() in i.lower():
#             a.append(i)
#
#     return a if a else ['None']
#
######################################################################


# def filter_list(l):
#     return list(filter(lambda x: isinstance(x, int), l))
#
#  [1, 2, 'a', 'b']
####################################################################

# def sum_no_duplicates(l):
#     new = dict()
#     for i in l:
#         if i not in new:
#             new[i] = 1
#         else:
#             new[i] += 1
#     summa = []
#     for key, value in new.items():
#         if value <= 1:
#             summa.append(key)
#
#     return sum(summa)
# def no_dubl(n):
#     return sum([i for i in set(n) if n.count(i) == 1])
#
################################################################
#
# def only_duplicates(st):
#
#     return ''.join(i for i in st if st.count(i) > 1)
#
#'abccdefee'
##################################################################
#
# def get_larger_numbers(a, b):
#     return [a1 if a1 > a2 else a2 for a1, a2 in zip(a, b)]
#     return [max(a1, b1) for a1, b1 in zip(a, b)]
##################################################################
#
# def count_red_beads(n):
#
#     total = '##'.join(i for i in "@"*n).count('#')
#     return 0 if total < 2 else total
#
#
# def count_red_beads(nb):
#     return max(0, 2 * (nb - 1))
################################################################
#
# def square_digits(num):
#
#     return int(''.join([str(i**2) for i in list(map(int, str(num)))]))
#################################################################
# def solution(s):
#
#     return ''.join(' ' + i if not i.islower() else i for i in s)
###################################################################
#
# def solution(n: list[int]) -> list[int]:
#
#     for i in range(len(n) - 1):
#         for j in range(len(n) - 1 - i):
#             if n[j] > n[j + 1]:
#                 n[j], n[j + 1] = n[j + 1], n[j]
#
#     return n

# def solution(n: list[int], target: int) -> list[int]:
#     r = dict()
#     for index, values in enumerate(n):
#         r[index] = values
#     ind = []
#     for key, value in r.items():
#         if target - value in r.values():
#             ind.insert(key, key)
#     return ind
#########################################################################
#
# def solution(n):
#     maximum = n[0]
#     for i in range(1, len(n)):
#         if n[i] < maximum:
#             print(n[i], maximum)
#             maximum = n[i]
#
#     return maximum
# def solved(n: list[int])-> int:
#     ans = 0
#     min_price = float('inf')
#     for price in n:
#         min_price = min(min_price, price)
#         ans = max(ans, price - min_price)
#
#     return ans
# def find_key(nums):
#######################################################
# def find_key(nums):
#
#     def next_levl(level):
#         res = dict()
#         new = [str(i) for i in nums]
#
#         for i in range(len(new)):
#             if new[i][level] not in res:
#                 res[new[i][level]] = 1
#             else:
#                 res[new[i][level]] += 1
#
#         for values, counts in res.items():
#             if counts == 1:
#                 return values
#
#     last = str()
#     for i in range(len(nums)):
#         last += next_levl(i)
#
#     return last
# def find_key(nums):
#     count = [*zip(*map(str, nums))]
#
#     return ''.join(next(x for x in c if c.count(x) == 1) for c in count)
#

#########################################################
#
# def duplicate_count(text):
#     count = dict()
#     for i in text.lower():
#         if i not in count:
#             count[i] = 1
#         else:
#             count[i] += 1
#     total = 0
#     for key, value in count.items():
#         if value > 1:
#             total += 1
#     return total
#
#
# def solution(text):
#     total = str()
#     new = text.upper()
#     for i in new:
#         total += i if new.count(i) > 1 else ''
#     return len(set(total))
########################################################################
#
# class Train:
#
#     @classmethod
#     def method1(cls, nums: list[int], target: int) -> tuple[int]:
#
#         tmp = tuple()
#         for i in range(len(nums)):
#             for j in range(i + 1, len(nums)):
#                 if (nums[i] + nums[j]) == target:
#                     tmp += (i, j)
#         return tmp
#
#     @classmethod
#     def method2(cls, nums: list[int], target: int) -> list[int]:
#
#         db = {}
#         for i, num in enumerate(nums):
#             db[num] = i
#
#         for i, num in enumerate(nums):
#             pair = target - num
#
#             if pair in db and db[pair] != i:
#                 return [i, db[pair]]

# class S:
#
#     def two_sum(self, arr, target):
#         arr.sort()
#         n = len(arr)
#         for i in range(n):
#             compliment = target - arr[i]
#             compliment_index = self.bs(arr, 0, n-1, compliment)
#             if compliment_index is not None:
#                 return [i, compliment_index]
#
#     def bs(self, arr, start, end, target):
#
#         if end == start:
#             if arr[start] == target:
#                 return start
#             return
#
#         mid = start + ((end - start) // 2)
#
#         if target == arr[mid]:
#             return mid
#         elif target < arr[mid]:
#             return self.bs(arr, start, mid - 1, target)
#         elif target > arr[mid]:
#             return self.bs(arr, mid + 1, end, target)
#
#
# if __name__ == '__main__':
#     arr = [1, 2, 3, 4, 5, 6, 10, 9]
#     target = 3
#     print(S().two_sum(arr, target))

###############################################################################

# arr = [1, 1, 4, 3, 3, 6, 6, 5, 2]
#
#
# class Solutions:
#
#     def method1(self, array: list[int]) -> list[int]:
#         return sorted(list(dict.fromkeys(array)))
#
#     def method2(self, array: list[int]) -> list[int]:
#         result = list()
#         for i, value in enumerate(array):
#             if value not in result:
#                 result.append(value)
#
#         return sorted(result)
##############################################################################
# class Solution:
#
#     def substring(self, nums):
#
#         db = {}
#         for i in nums:
#             if i not in db:
#                 db[i] = 1
#             else:
#                 db[i] += 1
#
#         for index, value in enumerate(nums):
#             if db[value] == 1:
#                 return index
##########################################################################
#
#
# import time
#
# a = 60
# while True:
#     timer = f'{a:02d}'
#     print(timer, end='\r')
#     time.sleep(0.5)
#     a += 1
#
#############################################################################

####################################### TASK from ChatGPT
# class Solution:
#     def method_0_1_2_(self, array):
#         mid = 0
#         low = 0
#         high = len(array) - 1
#
#         for i in range(len(array)):
#             if mid > high:
#                 break
#             elif array[mid] == 0:
#                 array[mid], array[low] = array[low], array[mid]
#                 mid += 1
#                 low += 1
#             elif array[mid] == 1:
#                 mid += 1
#             elif array[mid] == 2:
#                 array[mid], array[high] = array[high], array[mid]
#                 high -= 1
#
#         return array
#
#     def method_max_sum2(self, array):
#         current_sum = 0
#         max_sum = float('-inf')
#         for i in array:
#             current_sum += i
#             max_sum = max(max_sum, current_sum)
#             if current_sum < 0:
#                 current_sum = 0
#         return max_sum
#
#     def removing_duplicates(self, array):
#         return list(dict.fromkeys(array))
#
#     def intersection_with_duplicates(self, array1, array2):
#         res = []
#
#         if len(array1) > len(array2):
#             shorter, longer = array2, array1
#         else:
#             shorter, longer = array1, array2
#
#         for i in longer:
#             if i in shorter:
#                 res.append(i)
#         return res
#
#     def first_unic_char(self, n):
#         char_counts = {}
#         for i in n:
#             char_counts[i] = char_counts.get(i, 0) + 1
#
#         for index, values in enumerate(n):
#             if char_counts[values] == 1:
#                 return index
#         return -1
#
#     def unic_сhar(self, n):
#
#         for index, char in enumerate(n):
#             if n.count(char) == 1:
#                 return index
#         return -1
############################################################### TASK from ChatGPT
##################################################################################
#
#
# def solve(n):
#
#     if len(n) == 1:
#         return False
#
#     for i in range(1, len(n) // 2 + 1):
#         if len(n) % i == 0:
#             if tmp := n[:i] * (len(n) // i) == n:
#                 return True
#     return False
# def solve(n):
#
#     return (n * 2).find(n, 1) != len(n)
################################################################################
# a = [1, -2, 3, -5, 4, 2, -1]
# cur = 0
# max = 0
# for i in a:
#     cur += i
#     if cur < 0:
#         cur = 0
#     if cur > max:
#         max = cur
#
####################################################################################
# def happy_number(n, p):
#
#     def support(N):
#         return sum([int(i)**p for i in str(N)])
#
#     i = support(n)
#     array = [n, i]
#
#     while True:
#         res = support(i)
#         i = res
#         if i == 1:
#             return [1]
#
#         array.append(i)
#         if i == n:
#             break
#
#     return array
########################################################################################
# def is_happy(n, k):
#     def support(N):
#         return sum([int(i)**k for i in str(N)])
#
#     i = support(n)
#     seen = {n}
#     array = [n, i]
#
#     while True:
#         res = support(i)
#         i = res
#
#         if i == 1:
#             return [1]
#
#         if i in seen:
#
#             cycle_start = i
#             cycle = []
#             while True:
#                 cycle.append(cycle_start)
#                 cycle_start = support(cycle_start)
#                 if cycle_start == i:
#                     cycle.append(cycle_start)
#                     break
#             return cycle
#
#         seen.add(i)
#         array.append(i)

################################################################################################
# class Solution:
#
#     def second_max(self, nums: list[int]):
#
#         if len(nums) < 2:
#             return
#
#         if nums[1] > nums[0]:
#             max1, max2 = nums[1], nums[0]
#
#         else:
#             max1, max2 = nums[0], nums[1]
#
#         for num in nums[2:]:
#             if num > max1:
#                 max2 = max1
#                 max1 = num
#             elif num > max2:
#                 max2 = num
#
#         return max2, max1
#################################################################################################
#
# def find_ranges(nums):
#     if not nums:
#         return []
#
#     ind = nums[0]
#     arr = []
#
#     for i in range(1, len(nums)):
#         if nums[i] != nums[i - 1] + 1:
#             arr.append([ind, nums[ - 1]])
#             ind = nums[i]
#
#     arr.append([ind, nums[ - 1]])
#     return arr
#############################################################################################
# def con_characters(t):
#     counts = 1
#     start = 0
#     second = 1
#     while True:
#         if t[start] != t[second]:
#             start += 1
#             second += 1
#             if t[start] == t[second]:
#                 counts += 1
#             else:
#                 counts -= 1
#             return counts
#############################################################################################
# def solution(n):
#
#     start = 0
#     even = 0
#     not_even = 0
#     result = []
#
#     while True:
#
#         if n[start] % 2 == 0:
#             even += n[start]
#             start += 1
#             if n[start] % 2 == 0:
#                 even += n[start]
#                 result.append(even)
#             else:
#                 result.append(even)
#                 start += 1
#
#         not_even += n[start]
#         start += 1
#         if start == len(n):
#             break
#         if n[start] % 2 != 0:
#             not_even += n[start]
#             result.append(not_even)
#             start += 1
#         else:
#             result.append(not_even)
#             start += 1
#
#         if start == len(n):
#             break
#         else:
#             even = 0
#             not_even = 0
#
#     return result
###############################################################################
#
# def solution(n):
#
#     while True:
#
#         sum_arr = []
#         i = 0
#
#         while i < len(n):
#             current_sum = n[i]
#             i += 1
#
#             while i < len(n) and (n[i] % 2 == current_sum % 2):
#                 current_sum += n[i]
#                 i += 1
#
#             sum_arr.append(current_sum)
#
#         if sum_arr == n:
#             break
#         n = sum_arr
#
#     return n
#############################################################################
# def find_missing(sequence):
#
#     diff = (sequence[-1] - sequence[0]) // len(sequence)
#
#     i = 0
#     while i < len(sequence):
#         curr = sequence[i]
#         i += 1
#         if curr + diff != sequence[i]:
#             return curr + diff
# #
# def find_missing(sequence):
#
#     common_diff = (sequence[-1] - sequence[0]) // len(sequence)
#
#     for i in range(len(sequence) - 1):
#         if sequence[i] + common_diff != sequence[i + 1]:
#             return sequence[i] + common_diff
#
########################################################################################
#
# def sorted_array(array1, array2, m, n):
#     m_index = m - 1
#     n_index = n - 1
#     j = m + n - 1
#
#     while n_index >= 0:
#         if m_index >= 0 and array1[m_index] > array2[n_index]:
#             array1[j] = array1[m_index]
#             m_index -= 1
#         else:
#             array1[j] = array2[n_index]
#             n_index -= 1
#
#         j -= 1
#
#     return array1
########################################################################
#
#
# def find_missing_number(numbers):
#     for i in range(1, len(numbers) + 1):
#
#         if i not in numbers:
#             return i
#         elif i + 1 not in numbers:
#             return i + 1
#########################################################################
#
# def encode(st):
#     str_nums = {'a': '1', 'e': '2', 'i': '3', 'o': '4', 'u': '5'}
#     i = 0
#     new = str()
#     while i < len(st):
#         curr = st[i]
#         if curr in str_nums:
#             new += str_nums.get(curr)
#             i += 1
#         else:
#             new += curr
#             i += 1
#         if i == len(st):
#             break
#     return new
#
#
# def decode(st):
#     str_nums = {'1': 'a', '2': 'e', '3': 'i', '4': 'o', '5': 'u'}
#     i = 0
#     new = str()
#     while i < len(st):
#         curr = st[i]
#         if curr in str_nums:
#             new += str_nums.get(curr)
#             i += 1
#         else:
#             i += 1
#             new += curr
#
#         if i == len(st):
#             break
#     return new
########################################################################################
#
#
# def encode(s, t=str.maketrans("aeiou", "12345")):
#     return s.translate(t)
#
#
# def decode(s, t=str.maketrans("12345", "aeiou")):
#     return s.translate(t)
# ######################################################################################
#
# def chars(x: list[str]) -> int:
#
#     result, i = 0, 0
#
#     while i < len(x):
#         letter = x[i]
#         count = 0
#
#         while i < len(x) and x[i] == letter:
#             count += 1
#             i += 1
#
#         x[result] = letter
#         result += 1
#
#         if count > 1:
#             str_count = str(count)
#
#             x[result:result+len(str_count)] = list(str_count)
#             result += len(str_count)
#
#     return result
###############################################################################


a = ['A', 'A', 'A', 'B', 'B', 'B', 'C', 'E', 'F', 'G', 'G', 'G', 'G', 'G', 'G', 'G', 'G', 'G', 'G']

a[3 : 3 + 3] = list(str(3))

print(a)