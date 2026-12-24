import math as m
import random
import platform
import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt

mp.mp.dps = 60


def error(value, ref):
    return float(abs(mp.mpf(float(value))/ref-1))


def plot(xs, rows, labels, name, axis='x'):
    fig, ax = plt.subplots()
    for values, label in zip(rows, labels):
        ax.loglog(xs, values, 'o-', label=label)
    ax.set(xlabel=axis, ylabel='Относительная ошибка')
    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()
    fig.savefig(name+'.png')


def naive(values):
    total = 0.0
    for v in values:
        total += v
    return total


print(1, '√x, ln x, x−1, sin x')
print(0.5, 1/m.log(1.001), 1.000001/1e-6, 0)
a, b = 1+1e-8, 1
delta = 1e-9
print(2, 'cond', a/(a-b), b/(a-b))
print('Δf/δa', ((a+delta-b)-(a-b))/delta)
print('Прогноз и эксперимент', delta/(a-b), ((a+delta-b)-(a-b))/(a-b))
print('3 ε, корни, сдвиг, сдвиг/ε')
for e in [1e-2,1e-4,1e-6]:
    s = m.sqrt(e)
    print(e, 1-s, 1+s, s, s/e)
print('4 x, (x+10¹⁶)−10¹⁶, x')
for x in [0.01,1,2,3,100]:
    print(x, (x+1e16)-1e16, x)
print('5 b, ошибки корня')
for b in [1e4,1e8,1e12]:
    d = m.sqrt(b*b-4)
    ref = (mp.sqrt(mp.mpf(b)**2-4)-b)/2
    print(b, error((d-b)/2,ref), error(-2/(b+d),ref))

print('6 x, ошибки двух формул')
xs = [1e-2,1e-4,1e-6,1e-8,1e-10]
bad, good = [], []
for x in xs:
    ref = (1-mp.cos(x))/mp.mpf(x)**2
    bad.append(error((1-m.cos(x))/x**2,ref))
    good.append(error(2*m.sin(x/2)**2/x**2,ref))
    print(x, bad[-1], good[-1])
plot(xs, [bad,good], ['1 − cos x', '2 sin²(x/2)'], 'cos')
print('7 x, ошибки разности и дроби')
for x in [1e4,1e8,1e12,1e14,1e16]:
    ref = mp.sqrt(x+mp.mpf(1))-mp.sqrt(x)
    print(x, error(m.sqrt(x+1)-m.sqrt(x),ref), error(1/(m.sqrt(x+1)+m.sqrt(x)),ref))
print('8 x, ошибки log и log1p')
for x in [1e-2,1e-8,1e-12,1e-16]:
    ref = mp.log(1+mp.mpf(x))
    print(x, error(m.log(1+x),ref), error(m.log1p(x),ref))

print('9 n, ошибки цикла, sum, fsum')
ns = [100000,1000000,10000000]
rows = []
for n in ns:
    ref = mp.harmonic(n)
    data = [1/k for k in range(1,n+1)]
    rows.append([error(fn(data),ref) for fn in (naive,sum,m.fsum)])
    print(n, *rows[-1])
    del data
plot(ns, np.array(rows).T, ['Цикл','sum','fsum'], 'sum', 'n')
print('Наклон', np.polyfit(np.log(ns), np.log(np.array(rows)[:,0]),1)[0])
print('10 x, ошибки float32, float64, замены')
for x in xs[:4]:
    z = np.float32(x)
    ref = (1-mp.cos(x))/mp.mpf(x)**2
    print(x, error((np.float32(1)-np.cos(z))/(z*z),ref),
          error((1-m.cos(x))/x**2,ref), error(2*m.sin(x/2)**2/x**2,ref))
x = 1e-16
p, q = m.log(1+x), m.log2(1+x)*m.log(2)
print(11, p, q, p == q, 'эталон', float(mp.log1p(x)))
print('12 и 15   x, разность, дробь, эталон, две ошибки')
grid = np.logspace(2,16,8)
errors = []
for x in grid:
    p = m.sqrt(x+1)-m.sqrt(x)
    q = 1/(m.sqrt(x+1)+m.sqrt(x))
    ref = mp.sqrt(mp.mpf(x)+1)-mp.sqrt(x)
    errors.append(error(p,ref))
    print(f'{x:.0e} {p:.15g} {q:.15g} {float(ref):.15g} {errors[-1]:.3g} {error(q,ref):.3g}')
print('Наклон', np.polyfit(np.log(grid), np.log(errors),1)[0])
plot(grid, [errors, grid*m.ulp(1.0)], ['Разность корней', 'ε · x'], 'roots')

print(13, 'Python', platform.python_version(), 'NumPy', np.__version__)
for seed in [42,42,43]:
    random.seed(seed)
    values = [random.random() for _ in range(100000)]
    other = np.random.default_rng(seed).random(100000).tolist()
    for data in [values, other]:
        print(seed, sum(data), m.fsum(data), float(np.sum(data)))
print('14 Данные, цикл, fsum')
for data in [[1e300,1,-1e300], [1e-300,1e-300], [0], [1e-320]*2,
             [1,m.inf], [1,m.nan], [1e300,1e-300,0,1e-320,m.inf,m.nan]]:
    print(data, naive(data), m.fsum(data))
