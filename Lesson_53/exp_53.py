import numpy as np
import matplotlib.pyplot as plt

x = np.array([-0.2, 0.1, -1.1, 1.1])
#### activated function

def linear_f(X):
    a = 1
    b = 1
    return  a * X + b

def sigmoid_f(X):
    return 1 / (1 + np.exp(-X))


def tang_f(X):
    return (np.exp(X) - np.exp(-X)) / (np.exp(X) + np.exp(-X))


def relu_f(X):
    return [0 if i <= 0 else i for i in X]


def lucky_relu_f(X):
    a = 0.01
    return [a if i <= 0 else i for i in X]


def softmax_f(X):
    total = sum(X)
    return [i / total for i in X]


### Loss function ###

y_true = np.array([1, 0, 1, 1, 0])
y_pred = np.array([0.9, 0.1, 0.8, 0.6, 0.3])


def binary_cross_entropy(y_true, y_pred):
    epsilon = 1e-15
    y_pred = np.clip(y_pred, epsilon , 1 - epsilon)
    loss = -np.mean(y_true * np.log(y_pred) + (1 - y_true) * np.log(1 - y_pred))
    return loss

def categorical_cross_entropy(y_true, y_pred):
    epsilon = 1e-15
    y_pred = np.clip(y_pred, epsilon , 1 - epsilon)
    loss = -np.sum(y_true * np.log(y_pred)) / y_true.shape[0]
    return loss


y_true_one_hot = np.array([
    [0, 1, 0],  # Истинный класс 1
    [1, 0, 0],  # Истинный класс 0
    [0, 0, 1]   # Истинный класс 2
])


y_pred_softmax = np.array([
    [0.1, 0.8, 0.1],  # Модель уверена, что это класс 1
    [0.9, 0.05, 0.05], # Модель уверена, что это класс 0
    [0.2, 0.2, 0.6]    # Модель менее уверена, но предсказывает класс 2
])