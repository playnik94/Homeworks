
# q1 = int(input('Число = '))
# q2 = int(input('Число = '))
#
# e = int(input('Какую операцию вы хотите выполнить? \n 1 Сложение \n 2 Вычитание \n 3 Деление \n 4 Умножение \n'))
#
# if e == 1:
#     t = q1 + q2
#     y = 'сложение'
#     u = y
# if e == 2:
#     t = q1 - q2
#     i = 'вычитание'
#     u = i
# if e == 3:
#     t == q1 * q2
#     p = 'деление'
#     u = p
# if e == 4:
#     t = float(q1 / q2)
#     s = 'умножение'
#     u = s
# print ('Результат ',u,' = ',t)
#
# This function adds two numbers
# def add(x, y):
#     return x + y
#
#
# # This function subtracts two numbers
# def subtract(x, y):
#     return x - y
#
#
# # This function multiplies two numbers
# def multiply(x, y):
#     return x * y
#
#
# # This function divides two numbers
# def divide(x, y):
#     return x / y
#
#
# print("Select operation.")
# print("1.Add")
# print("2.Subtract")
# print("3.Multiply")
# print("4.Divide")
#
# while True:
#     # take input from the user
#     choice = input("Enter choice(1/2/3/4): ")
#
#     # check if choice is one of the four options
#     if choice in ('1', '2', '3', '4'):
#         num1 = float(input("Enter first number: "))
#         num2 = float(input("Enter second number: "))
#
#         if choice == '1':
#             print(num1, "+", num2, "=", add(num1, num2))
#
#         elif choice == '2':
#             print(num1, "-", num2, "=", subtract(num1, num2))
#
#         elif choice == '3':
#             print(num1, "*", num2, "=", multiply(num1, num2))
#
#         elif choice == '4':
#             print(num1, "/", num2, "=", divide(num1, num2))
#
#         # check if user wants another calculation
#         # break the while loop if answer is no
#         next_calculation = input("Let's do next calculation? (yes/no): ")
#         if next_calculation == "no":
#             break
#
#     else:
#         print("Invalid Input")

import socket
import logging

module_logger = logging.getLogger("client.new")

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect(('localhost', 55000))
comment = input(' ')
sock.send(bytes(comment, encoding='UTF-8'))
data = sock.recv(1024)
logger = logging.getLogger("newApp.dz.add")
logger.info(f"Send massage")
sock.close()
print(data)
logger.info(f"Close connection")