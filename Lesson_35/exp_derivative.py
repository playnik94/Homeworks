import sympy as sp
from polars.selectors import integer

w, b, x, y = sp.symbols('w b x y')
N, i = sp.symbols('N i', integer=True)

loss_i = (y - (w * x + b))**2

grad_w_i = sp.diff(loss_i, w)
grad_b_i = sp.diff(loss_i, b)

print(f'loss function: {loss_i}')
print(f'derivative to respect to w: {grad_w_i}')
print(f'derivative to respect to b: {grad_b_i}')