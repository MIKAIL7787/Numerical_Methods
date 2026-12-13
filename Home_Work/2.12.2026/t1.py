import numpy as np
import matplotlib.pyplot as plt

b = np.array([6.0, 25.0, -11.0])

matrices = {
    "A1": np.array([[10, -1, 2], [-1, 11, -1], [2, -1, 10]], dtype=float),
    "A2": np.array([[5, -1, 2], [-1, 6, -1], [2, -1, 5]], dtype=float),
    "A3": np.array([[3, -1, 2], [-1, 4, -1], [2, -1, 3]], dtype=float),
}


def check_diagonal_dominance(A, name):
    print(f"\n--- Проверка преобладания для {name} ---")
    print(f"{'Строка':<8} | {'|a_ii|':<8} | {'Сумма ост.':<12} | {'Доминирует ли?'}")
    print("-" * 50)
    is_strictly_dominant = True
    for i in range(A.shape[0]):
        diag = abs(A[i, i])
        off_diag = sum(abs(A[i, j]) for j in range(A.shape[1]) if i != j)
        dom = diag > off_diag
        if not dom:
            is_strictly_dominant = False
        print(f"{i + 1:<8} | {diag:<8.1f} | {off_diag:<12.1f} | {'Да' if dom else 'Нет'}")
    return is_strictly_dominant


def jacobi(A, b, eps=1e-10, max_iter=1000):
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

plt.figure(figsize=(10, 6))
colors = {"A1": "green", "A2": "blue", "A3": "red"}
summary_rows = []

for name, A in matrices.items():
    dom_status = check_diagonal_dominance(A, name)

    x_sol, iters, status, residuals = jacobi(A, b, eps=1e-10)

    plt.semilogy(range(1, len(residuals) + 1), residuals, label=f"{name} ({iters} итер.)", color=colors[name],
                 linewidth=2)

    D_inv = np.diag(1.0 / np.diag(A))
    B_J = np.eye(len(b)) - np.dot(D_inv, A)
    rho = np.max(np.abs(np.linalg.eigvals(B_J)))

    k_theor = np.log(1e-10) / np.log(rho)

    summary_rows.append((name, "Да" if dom_status else "Нет (нестрогое)", f"{iters} ({status})", rho, k_theor))

plt.title("Сходимость метода Якоби (норма невязки по итерациям)")
plt.xlabel("Номер итерации (k)")
plt.ylabel("Норма невязки ||Ax - b|| (log шкала)")
plt.grid(True, which="both", linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.show()

print("\n" + "=" * 80)
print(f"{'Матрица':<8} | {'Доминирование':<16} | {'Итераций':<18} | {'rho(B_J)':<10} | {'Теор. оценка k'}")
print("=" * 80)
for row in summary_rows:
    print(f"{row[0]:<8} | {row[1]:<16} | {row[2]:<18} | {row[3]:<10.4f} | {row[4]:.1f}")
