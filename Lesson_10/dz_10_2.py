def division_of_numbers(num, divider):
    return num / divider


try:
    division_of_numbers(2, 0)
except ZeroDivisionError as E:
    print(E)

try:
    division_of_numbers('2', '5')
except TypeError as E:
    print(E)


