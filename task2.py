import random

# Функція для інтегрування
def f(x):
    return x ** 2

a = 0      # нижня межа
b = 2      # верхня межа
max_y = f(b)

N = 100000     # Кількість випадкових точок

# Лічильник точок під кривою
points_under = 0

for _ in range(N):
    x = random.uniform(a, b)
    y = random.uniform(0, max_y)
    if y <= f(x):
        points_under += 1

integral_mc = (b - a) * max_y * (points_under / N)
print(f"Інтеграл методом Монте-Карло: {integral_mc:.5f}")
print(f"Згенеровано точок: {N}")



from scipy.integrate import quad

# SciPy.quad 
result, error = quad(f, a, b)

print(f"Інтеграл через SciPy (quad): {result:.5f}")
print(f"Абсолютна помилка quad: {error:.2e}")
