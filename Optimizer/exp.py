from sklearn.datasets import make_classification
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from func import RandomMiniBatches, initilization, model_forward, cost_f, backward, update_params, predict
from adam import initilization_Adam, update_params_with_Adam
from RMSprop import initilization_RMS, update_params_with_RMS
from momentum import initilization_moment, update_params_with_momentum
import numpy as np

np.random.seed(1)
x, y = make_classification(n_samples=100, n_features=1,
                           n_classes=2, n_redundant=0,
                           n_repeated=0, n_informative=1,
                           n_clusters_per_class=1, random_state=1)

x_train, x_test, y_train, y_test = train_test_split(x, y, random_state=1, train_size=0.7)


def model(X, Y, learning_rate, num_iter, hidden_size, keep_prob, optimizer):
    L = len(hidden_size)
    params = initilization(X.shape[1], hidden_size)
    costs = []
    itr = []

    if optimizer == 'momentum':
        v = initilization_moment(params)

    elif optimizer == 'rmsprop':
        s = initilization_RMS(params)

    elif optimizer == 'adam':
        v, s = initilization_Adam(params)

    for i in range(1, num_iter):
        MiniBatches = RandomMiniBatches(X, Y, 32)  # GET RAMDOMLY MINIBATCHES
        p, q = MiniBatches[2]
        for MiniBatch in MiniBatches:  # LOOP FOR MINIBATCHES

            (MiniBatch_X, MiniBatch_Y) = MiniBatch

            cache, A = model_forward(MiniBatch_X, params, L, keep_prob)  # FORWARD PROPOGATIONS
            cost = cost_f(A, MiniBatch_Y)  # COST FUNCTION
            grad = backward(MiniBatch_X, MiniBatch_Y, params, cache, L, keep_prob)  # BACKWARD PROPAGATION

            if optimizer == 'momentum':
                params = update_params_with_momentum(params, grad, v, beta=0.9, learning_rate=learning_rate)

            elif optimizer == 'rmsprop':
                params = update_params_with_RMS(params, grad, s, beta=0.9, learning_rate=learning_rate)

            elif optimizer == 'adam':
                params = update_params_with_Adam(params, grad, v, s, beta1=0.9, beta2=0.999,
                                                 learning_rate=learning_rate, t=i)  # UPDATE PARAMETERS
            elif optimizer == "minibatch":
                params = update_params(params, grad, learning_rate=learning_rate)

        if i % 5 == 0:
            costs.append(cost)
            itr.append(i)
            if i % 100 == 0:
                print('cost of iteration______{}______{}'.format(i, cost))
    return params, costs, itr


params, cost_sgd,itr = model(x_train, y_train, learning_rate = 0.01,
               num_iter=500, hidden_size=[100, 1],keep_prob=1,optimizer='minibatch')
Y_train_pre = predict(x_train, params, 2)
print('train_accuracy------------', accuracy_score(Y_train_pre, y_train))

print(Y_train_pre)