import numpy as np

m = np.arange(24).reshape(6, 4)
print(m, m.shape, m.ndim, m.size, m.dtype)
for shape in [(4,6), (2,3,4), (24,)]:
    result = m.reshape(shape)
    print(result, np.array_equal(result.ravel(), m.ravel()))
col = m[:, 2]
old = col[0]
col[0] = -1
print(m)
col[0] = old
large = m[m > 10]
print(large, large.mean())
centered = m - m.mean(axis=1, keepdims=True)
print(centered, centered.sum(axis=1))
