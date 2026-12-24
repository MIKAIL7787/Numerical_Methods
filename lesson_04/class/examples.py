import numpy as np

a = np.arange(12).reshape(3, 4)
print(a, a.shape, a.size, a.dtype)
print(a.T, a[:, 1], a[1:, :2])
print(a.sum(axis=0), a.sum(axis=1))
print(a * a, a @ a.T)
print(a[a % 2 == 0])
print(a - a.mean(axis=1, keepdims=True))
print(np.linspace(0, 1, 5))
print(np.eye(3), np.zeros_like(a), np.ones((2, 3)))
