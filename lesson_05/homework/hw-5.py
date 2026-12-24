import math
import time
import tracemalloc
import numpy as np


def measure(fn, data):
    times = []
    for _ in range(3):
        start = time.perf_counter()
        result = fn(data)
        times.append(time.perf_counter() - start)
    return result, min(times)


def compare(name, data, loop, vector):
    a, t1 = measure(loop, data)
    b, t2 = measure(vector, data)
    if isinstance(a, tuple):
        for x, y in zip(a, b):
            assert np.allclose(x, y)
    else:
        assert np.allclose(a, b)
    print(f'{name:20} {t1*1000:9.3f} {t2*1000:9.3f} {t1/t2:7.1f}   OK')
    return a, b


def total(a):
    s = 0.0
    for x in a:
        s += x
    return s


def stats(a):
    avg = total(a) / len(a)
    return avg, math.sqrt(total((x-avg)**2 for x in a) / len(a))


def center(m):
    means = [total(col)/len(m) for col in m.T]
    return [[x-means[j] for j, x in enumerate(row)] for row in m]


def maximum(a):
    pos = 0
    for i, x in enumerate(a):
        if x > a[pos]:
            pos = i
    return a[pos], pos


def loop_version(m):
    sums = [total(row) for row in m]
    pairs = [maximum(col) for col in m.T]
    values, indices = zip(*pairs)
    return sums, values, indices


def numpy_version(m):
    return m.sum(axis=1), m.max(axis=0), m.argmax(axis=0)


print('Задача                Цикл, мс NumPy, мс  Во сколько раз')
for n in (100000, 1000000, 10000000):
    a = np.random.default_rng(42).normal(size=n)
    compare(f'Сумма {n}', a, total, np.sum)

rng = np.random.default_rng(42)
a = rng.normal(size=1000000)
m = np.random.default_rng(42).normal(size=(100000, 10))
compare('Среднее и σ', a, stats, lambda v: (v.mean(), v.std()))
compare('sin(x) + x²', a, lambda v: [math.sin(x)+x*x for x in v], lambda v: np.sin(v)+v*v)
compare('Границы 0 и 1', a, lambda v: [min(1, max(0, x)) for x in v], lambda v: v.clip(0, 1))
compare('Суммы строк', m, lambda v: [total(row) for row in v], lambda v: v.sum(axis=1))
compare('Центрирование', m, center, lambda v: v-v.mean(axis=0))
compare('Максимум и индекс', a, maximum, lambda v: (v.max(), v.argmax()))
ways = (lambda v: [x for x in v if x > 0], lambda v: v[v > 0])
compare('Положительные', a, *ways)
for fn in ways:
    tracemalloc.start()
    result = fn(a)
    print('Пик памяти, МиБ', round(tracemalloc.get_traced_memory()[1]/2**20, 2))
    tracemalloc.stop()
compare('Модуль', a, lambda v: [abs(x) for x in v], np.abs)
compare('Между -1 и 1', a, lambda v: [x for x in v if -1 < x < 1], lambda v: v[abs(v)<1])
m = np.random.default_rng(42).normal(size=(200000, 5))
x, y = compare('Матрица 200000 × 5', m, loop_version, numpy_version)
print('Суммы совпали', np.allclose(x[0], y[0]))
print('Максимумы совпали', np.array_equal(x[1], y[1]), y[1].round(4))
print('Индексы совпали', np.array_equal(x[2], y[2]), y[2])
