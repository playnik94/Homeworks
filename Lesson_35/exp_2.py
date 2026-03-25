import numpy as np

# Генерируем синтетические данные
np.random.seed(0)
X = 2 * np.random.rand(100, 1)  # 100 примеров
y = 4 + 3 * X + np.random.randn(100, 1)  # y = 4 + 3x + шум

# Инициализация параметров
w = 0.0  # Начальный вес
b = 0.0  # Начальное смещение
learning_rate = 0.01
n_epochs = 1000  # Количество итераций

# Градиентный спуск
for epoch in range(n_epochs):
    # 1. Вычисляем предсказания модели
    y_pred = w * X + b

    # 2. Вычисляем ошибки
    errors = y_pred - y

    # 3. Вычисляем градиенты (производные) по w и b
    # dL/dw = 1/N * sum(2 * (y_pred - y) * X)
    grad_w = (2 / len(X)) * np.sum(errors * X)

    # dL/db = 1/N * sum(2 * (y_pred - y))
    grad_b = (2 / len(X)) * np.sum(errors)

    # 4. Обновляем веса
    w = w - learning_rate * grad_w
    b = b - learning_rate * grad_b

# Выводим итоговые значения
print(f"Оптимальный вес (w): {w[0]:.4f}")
print(f"Оптимальное смещение (b): {b[0]:.4f}")
# Ожидаемый результат: w ~= 3, b ~= 4