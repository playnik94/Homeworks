import numpy as np
from math import log
from matplotlib import pyplot


p = [1, 1, 1, 1, 1, 0, 0, 0, 0, 0]
q = [0.8, 0.9, 0.9, 0.6, 0.8, 0.1, 0.4, 0.2, 0.1, 0.3]

def cross_entropy(p, q):
    return -sum([p[i] * np.log(q[i]) for i in range(len(p))])

result = list()
for i in range(len(p)):
    expected = [1.0 - p[i], p[i]]
    predicted = [1.0 - q[i], q[i]]
    ce = cross_entropy(expected, predicted)
    print(f'y={p[i]} yhat={q[i]} ce % {ce:.3f}')
    result.append(ce)

mean_ce = np.mean(result)
print(f'Average Cross Entropy: {mean_ce}')


# calculate cross-entropy
def cross_entropy2(p, q, ets=1e-15):
	return -sum([p[i]*log(q[i]+ets) for i in range(len(p))])

target = [0.0, 1.0]
probs = [1.0, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1]

dists = [[1.0 - p, p] for p in probs]
ents = [cross_entropy2(target, d) for d in dists]


pyplot.plot([1-p for p in probs], ents, marker='.')
pyplot.title('Probability Distribution vs Cross-Entropy')
pyplot.xticks([1-p for p in probs], ['[%.1f,%.1f]'%(d[0],d[1]) for d in dists], rotation=70)
pyplot.subplots_adjust(bottom=0.2)
pyplot.xlabel('Probability Distribution')
pyplot.ylabel('Cross-Entropy (nats)')
pyplot.show()



# import numpy as np
#
#
# def categorical_cross_entropy_loss(y_true_onehot, y_pred_proba, epsilon=1e-12):
#     """
#     Рассчитывает Категориальную Кросс-Энтропию (CCE) для батча данных.
#
#     Args:
#         y_true_onehot (np.array): Истинные метки в one-hot формате (форма: N x C).
#         y_pred_proba (np.array): Предсказанные вероятности (после Softmax) (форма: N x C).
#         epsilon (float): Малое число для численной стабильности (чтобы избежать log(0)).
#
#     Returns:
#         float: Среднее значение потерь кросс-энтропии по всему батчу.
#     """
#
#     N = y_true_onehot.shape[0]
#
#     y_pred_proba = np.clip(y_pred_proba, epsilon, 1. - epsilon)
#
#     log_likelihood = -np.log(y_pred_proba)
#
#     loss_per_example = np.sum(y_true_onehot * log_likelihood, axis=1)
#
#     mean_loss = np.mean(loss_per_example)
#
#     return mean_loss
#
#
# y_true = np.array([
#     [0, 0, 1, 0],  # Пример 1: Истинный класс 2
#     [1, 0, 0, 0],  # Пример 2: Истинный класс 0
#     [0, 1, 0, 0]  # Пример 3: Истинный класс 1
# ])
#
# y_pred = np.array([
#     [0.1, 0.2, 0.6, 0.1],  # Модель почти угадала (0.6 для класса 2)
#     [0.9, 0.05, 0.05, 0.0],  # Модель очень уверена и угадала (0.9 для класса 0)
#     [0.1, 0.1, 0.7, 0.1]  # Модель ошиблась (0.7 для класса 2, истинный - 1)
# ])