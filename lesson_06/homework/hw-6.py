import timeit
import tracemalloc
import matplotlib.pyplot as plt
import numpy as np

sizes = [100, 1000, 10000, 100000]
fig, ax = plt.subplots(figsize=(7, 4))
for kind in (list, set, dict):
    times = []
    for n in sizes:
        data = dict.fromkeys(range(n)) if kind is dict else kind(range(n))
        t = min(timeit.repeat('-1 in data', globals={'data': data}, number=1000, repeat=5))
        times.append(t*1000)
    print(kind.__name__, 'мкс за проверку', np.round(times, 4))
    ax.loglog(sizes, times, 'o-', label=kind.__name__)
ax.set(xlabel='Число элементов', ylabel='Время одной проверки, мкс')
ax.legend()
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig('search.png')


def squares(n):
    values = []
    for i in range(n):
        values.append(i*i)
    return values


methods = {'append': squares, 'списковое включение': lambda n: [i*i for i in range(n)],
           'map': lambda n: list(map(lambda i: i*i, range(n)))}
sizes = [50000, 200000, 800000]
fig, (a, b) = plt.subplots(1, 2, figsize=(13, 5))
for j, (name, fn) in enumerate(methods.items()):
    times, memory = [], []
    for n in sizes:
        times.append(min(timeit.repeat(lambda: fn(n), number=1, repeat=5))*1000)
        tracemalloc.start()
        result = fn(n)
        memory.append(tracemalloc.get_traced_memory()[1]/2**20)
        tracemalloc.stop()
        assert len(result) == n and result[-1] == (n-1)**2
    print(name, 'мс', np.round(times, 2), 'МиБ', np.round(memory, 2))
    a.plot(sizes, times, 'o-', label=name)
    b.bar(np.arange(3)+(j-1)*0.25, memory, 0.25, label=name)
a.set(xlabel='Размер списка', ylabel='Время, мс', xticks=sizes)
b.set_xticks(range(3), [f'N={n}' for n in sizes])
b.set_ylabel('Пиковая память, МиБ')
for ax in (a, b):
    ax.legend()
fig.tight_layout()
fig.savefig('squares.png')
print('Все три списка хранят одинаковые числа .')
print('В списковом включении нет отдельного вызова append .')
print('В map для каждого числа вызывается lambda .')
