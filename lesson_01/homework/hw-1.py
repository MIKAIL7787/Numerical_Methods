import math as m
from decimal import Decimal, getcontext
import numpy as np
import matplotlib.pyplot as plt


def relative_error(approx, exact):
    return abs(approx-exact)/abs(exact) if exact else float('inf')


def report(value, exact):
    print(f'{value:.17g}   Δ={abs(value-exact):.7g}   δ={100*relative_error(value,exact):.7g}%')


def loop(a):
    s = 0.0
    for v in a:
        s += v
    return s


print('1–3')
for x, y in [(3.14,m.pi), (2.718,m.e), (9.8,9.81), (0.333,1/3), (1247,1250), (9.7,10)]:
    report(x, y)
print('При нуле', relative_error(1,0))
print(4, 47.3/1.001, 47.3/0.999)
print(5, 0.3/0.005)
print(6, '4.520e-3, 1.2e3, 1.200e0, 1.003e1, 3.050e-2, 2.5e5')
print(7, round(4.738291, 2), '± 0.02')
print(8, [round(x) for x in (0.5,1.5,2.5,3.5,-0.5,-1.5,-2.5)])
rng = np.random.default_rng(42)
a = rng.integers(0, 10, 1000000)+0.5
print('Сдвиг вверх и к чётному', sum(np.ceil(a)-a), sum(np.rint(a)-a))
print(9)
a = [1/k for k in range(1,101)]
ref = m.fsum(a)
s = loop(a)
rounded = loop(round(v,3) for v in a)
report(s, ref)
report(rounded, ref)
print('Отношение ошибок', abs(rounded-ref)/abs(s-ref) if s != ref else 'не определено, первая ошибка равна нулю')
x = 0.1+0.2
print(10, x == 0.3, m.isclose(x,0.3))
report(x, 0.3)
print(11)
report((1+1e-15)-1, 1e-15)
b = 1e8
d = m.sqrt(b*b-4)
getcontext().prec = 50
root = -2/(Decimal(b)+(Decimal(b)**2-4).sqrt())
for x in [(-b+d)/2, -2/(b+d)]:
    print(x, 'δ', float(relative_error(Decimal(x), root)))
print('12 Способ, сумма, ошибки')
a = [0.1]*1000000
for fn in [loop, sum, m.fsum]:
    print(fn.__name__, end=' ')
    report(fn(a), 100000)
print(13)
a = [1e-10]*500000 + [1e6]*500000
report(loop(a), m.fsum(a))
report(loop(reversed(a)), m.fsum(a))
x = 1
errors = []
for k in range(1,10001):
    x *= 1.0001
    errors.append(relative_error(x,m.exp(k*m.log(1.0001))))
print(14, x, 'максимум', max(errors))
for limit in [1e-9,1e-6,1e-3]:
    print(limit, next((i for i,e in enumerate(errors,1) if e>limit), 'не превышен'))
plt.plot(range(1,10001), errors, linewidth=0.7)
plt.xlabel('Шаг')
plt.ylabel('Относительная ошибка')
plt.tight_layout()
plt.savefig('product.png')
getcontext().prec = 28
money = Decimal(0)
coin = Decimal('0.01')
kopecks = 0
for i in range(1000000):
    money += coin
    kopecks += 1
print(15, money, kopecks/100)
report(loop([0.01]*1000000), 10000)
a = rng.random(100000).tolist()
avg = m.fsum(a)/len(a)
print(16, 'Среднее и ошибка в единицах ε')
for v in [loop(a)/len(a), sum(a)/len(a), avg, np.mean(a)]:
    print(v, abs(v-avg)/m.ulp(1.0))
