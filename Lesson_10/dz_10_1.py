
def find_month(month):
    names = {1:'January', 2:'February', 3:'March', 4:'April', 5:'May', 6:'June',
             7:'July', 8:'August', 9:'September', 10:'October', 11:'November', 12:'December'}

    if not isinstance(month, int):
        raise TypeError(f'{month} Must be number or float')
    if not (1 <= month <= 12):
        raise ValueError(f'Month must be between 1 and 12, got {month}')
    return month, names[month]


try:
    find_month(13)
except ValueError as e:
    print(f'Error {e}')
try:
    find_month(0)
except TypeError as e:
    print(f'Error {e}')

try:
    find_month('12')
except ValueError as e:
    print(f'Error {e}')
try:
    find_month(0)
except TypeError as e:
    print(f'Error {e}')