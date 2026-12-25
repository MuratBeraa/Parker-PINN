"""
x = 2.0,  hedef = 0.0
w = 0.3,  b = 0.4,  v = 2.0,  c = -0.5
"""

import torch

lr = 0.1


# INPUTS
x = torch.tensor(2.0)
target = torch.tensor(0.0)

# COEFFICENTS
w = torch.tensor(0.3, requires_grad=True)
b = torch.tensor(0.4, requires_grad=True)
v = torch.tensor(2.0, requires_grad=True)
c = torch.tensor(-0.5, requires_grad=True)

for i in range(1,4):
    print(i)

    # EQUATIONS
    z = w * x + b
    h = torch.tanh(z)
    y = v * h + c
    Loss = (y - target) ** 2

    Loss.backward()

    with torch.no_grad():
        w -= lr * w.grad
        b -= lr * b.grad
        v -= lr * v.grad
        c -= lr * c.grad

    w.grad = None
    b.grad = None
    v.grad = None
    c.grad = None

    print(w, b, v, c)
