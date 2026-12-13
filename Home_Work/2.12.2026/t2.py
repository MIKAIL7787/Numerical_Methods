import numpy as np
import matplotlib.pyplot as plt

def jacobi(A, b, eps=1e-10, max_iter=200):
    n = len(b)
    x = np.zeros(n)
    D = np.diag(A)
    R = A - np.diagflat(D)
    residuals = []
    
    for k in range(1, max_iter + 1):
        x_new = (b - np.dot(R, x)) / D
        res = np.linalg.norm(np.dot(A, x_new) - b)
        residuals.append(res)
        
        if np.linalg.norm(x_new - x, ord=np.inf) < eps:
            return x_new, k, "Сошлось", residuals
        x = x_new
        
    return x, max_iter, "Не сошлось", residuals

alphas = [0.5, 0.8, 0.9, 0.99, 1.01, 1.1, 1.5]
b = np.array([1.0, 1.0])
residuals_dict = {}

print(f"{'alpha':<8} | {'Статус':<12} | {'Итераций':<10} | {'Финальная невязка'}")
print("-" * 55)

for alpha in alphas:
    A = np.array([[1.0, alpha], [alpha, 1.0]])
    x_sol, iters, status, res_history = jacobi(A, b, eps=1e-10, max_iter=200)
    final_res = res_history[-1]
    print(f"{alpha:<8.2f} | {status:<12} | {iters:<10} | {final_res:.2e}")
    
    if alpha in [0.99, 1.01]:
        residuals_dict[alpha] = res_history

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

alpha_range = np.linspace(0, 2, 200)
rhos = []
for a in alpha_range:
    A_temp = np.array([[1.0, a], [a, 1.0]])
    D_inv = np.diag(1.0 / np.diag(A_temp))
    B_J = np.eye(2) - np.dot(D_inv, A_temp)
    rhos.append(np.max(np.abs(np.linalg.eigvals(B_J))))

ax1.plot(alpha_range, rhos, label=r"$\rho(B_J) = |\alpha|$", color="blue", linewidth=2)
ax1.axhline(1.0, color="gray", linestyle="--", label=r"Граница $\rho = 1$")
ax1.scatter([1.0], [1.0], color="red", zorder=5, s=60, label=r"Точка расходимости ($\alpha = 1, \rho = 1$)")
ax1.set_title(r"Зависимость спектрального радиуса $\rho(B_J)$ от $\alpha$")
ax1.set_xlabel(r"Параметр $\alpha$")
ax1.set_ylabel(r"Спектральный радиус $\rho(B_J)$")
ax1.grid(True, linestyle="--", alpha=0.6)
ax1.legend()

ax2.semilogy(range(1, len(residuals_dict[0.99]) + 1), residuals_dict[0.99], 
             label=r"$\alpha = 0.99$ (сходится, $\rho < 1$)", color="green", linewidth=2)
ax2.semilogy(range(1, len(residuals_dict[1.01]) + 1), residuals_dict[1.01], 
             label=r"$\alpha = 1.01$ (расходится, $\rho > 1$)", color="red", linewidth=2)
ax2.set_title(r"Поведение невязки вблизи границы сходимости")
ax2.set_xlabel("Номер итерации (k)")
ax2.set_ylabel(r"Норма невязки $||Ax - b||$ (log шкала)")
ax2.grid(True, which="both", linestyle="--", alpha=0.6)
ax2.legend()

plt.tight_layout()
plt.show()
