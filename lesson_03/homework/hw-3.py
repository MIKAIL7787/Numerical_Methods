from decimal import Decimal
import numpy as np

np.set_printoptions(precision=4, suppress=True)
a = np.arange(60).reshape(3,4,5)
print(1, a.shape, a.ndim, a.size, a.dtype, a.strides, a.flags.c_contiguous)
v = np.arange(1,5)
for x in [v, v/2, v//2, v/2.0, v[:3].astype('int8')+127]:
    print(2, x, x.dtype)
errors = []
for dtype in [np.float32, np.float64]:
    e = abs(Decimal(float(dtype(0.1)))-Decimal('0.1'))
    errors.append(e)
    print(3, dtype.__name__, e)
print('Отношение', errors[0]/errors[1])
for a in [np.zeros((2,3)), np.zeros((2,3), "float32"), np.ones((2,3), "int16"), np.full((2,3), 7, "uint8")]:
    print(4, a.dtype, a.nbytes)
for kind in ['int8','int32','int64','float32','float64','bool']:
    a = np.zeros((1000,1000), dtype=kind)
    print(4, kind, a.itemsize, a.nbytes)
v = np.arange(24)
for shape in [(4,6),(2,3,4),(2,2,6),(24,)]:
    a = v.reshape(shape)
    print(5, shape, np.shares_memory(a,v), np.array_equal(a.ravel(),v))
t = v.reshape(4,6).T
print('Общая память после транспонирования и выпрямления', np.shares_memory(t,t.reshape(24)))
m = np.arange(12).reshape(3,4)
f, r = m.flatten(), m.ravel()
f[0], r[1] = 999, 888
print(6, m, f, r, sep='\n')
v = np.arange(5)
col, row = v[:,None], v[None,:]
print(7, v.T.shape, col.shape, row.shape, col.squeeze().shape, col+row)
a = np.arange(6).reshape(2,3)
t = a.T
t[0,1] = 999
print(8, a, t, a.strides, t.strides)
a = np.arange(6).reshape(2,3)
b = np.arange(6).reshape(3,2)
print(9, a@b, b@a, a*b.T)
try:
    print(a*b)
except ValueError:
    print('Для * формы несовместимы .')
d = np.diag([1,2,3])
print(np.array_equal(d*d,d@d))
m = np.arange(12).reshape(3,4)
print(10, m.sum(0), m.sum(1), m.sum(), m.mean(0), m.mean(1), m.argmax(0), m.max(1), m.argmax(1))
assert np.array_equal([sum(c) for c in m.T], m.sum(0))
a = np.random.default_rng(42).normal(size=(5,3))
for axis in [0,1]:
    avg = a.mean(axis=axis, keepdims=True)
    std = a.std(axis=axis, keepdims=True)
    z = (a-avg)/std
    print(11, axis, avg.squeeze().shape, avg.shape, z.mean(axis), z.std(axis))
try:
    print(a-a.mean(1))
except ValueError:
    print('Размеры (5,3) и (5,) несовместимы .')
v = np.arange(10)
part = v[2:5]
copy = part.copy()
part[0], copy[1] = 999, -5
print(12, v, part, copy)
a = np.random.default_rng(0).normal(size=20)
print(13, a[a>0], a[(a>-1)&(a<1)], a[[0,5,10,15]], a[abs(a)>2])
a[a<0] = 0
print(a)
x = np.random.default_rng(1).normal(size=(100,3))
z = (x-x.mean(0))/x.std(0)
dist = np.linalg.norm(z[:,None,:]-z[None,:,:], axis=2)
print(14, dist.shape, dist[:4,:4], np.allclose(dist,dist.T))
assert np.allclose(dist.diagonal(),0)
data = np.random.default_rng(42).normal(20,2,(30,4))
data[7,2] = 100
mask = abs(data-data.mean(0)) > 3*data.std(0)
print(15, data.shape, data.dtype, data.size, np.argwhere(mask), data[mask])
data[mask] = np.nan
clean = np.where(mask, np.nanmean(data,0), data)
print(clean)
print(np.array_equal(clean.T.T,clean), np.array_equal(clean.ravel().reshape(data.shape),clean))
print(clean.mean(0), clean.std(0))
z = (clean-clean.mean(0))/clean.std(0)
print(z.mean(0), z.std(0))
assert np.allclose(z.mean(0),0) and np.allclose(z.std(0),1)
