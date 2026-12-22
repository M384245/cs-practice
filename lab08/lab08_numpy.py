import numpy as np

# ==========================================
# Задание 1. Создание векторов и матриц — 0,3 балла
# ==========================================
hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("--- Задание 1 ---")
print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)

# ==========================================
# Задание 2. Индексы и срезы в векторе — 0,3 балла
# ==========================================
print("\n--- Задание 2 ---")
print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы с индексами 2–5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("В обратном порядке:", hours[::-1])


# ==========================================
# Задание 3. Строки и столбцы таблицы — 0,4 балла
# ==========================================
temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("\n--- Задание 3 ---")
print("Форма:", temperatures.shape)
print("Число измерений:", temperatures.ndim)
print("Число элементов:", temperatures.size)
print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:\n", temperatures[:2, 1:])
central = temperatures[0:2, 1:3]
print("Центральный фрагмент 2x2:\n", central)
print("Форма центрального фрагмента:", central.shape)

# ==========================================
# Задание 4. Прямоугольные срезы — 0,3 балла
# ==========================================
matrix = np.arange(1, 26).reshape(5, 5)

print("\n--- Задание 4 ---")
first_three = matrix[:3]
print("Первые три строки:\n", first_three, "\nshape:", first_three.shape)

last_two = matrix[-2:]
print("Последние две строки:\n", last_two, "\nshape:", last_two.shape)

first_two_cols = matrix[:, :2]
print("Первые два столбца:\n", first_two_cols, "\nshape:", first_two_cols.shape)

middle_block = matrix[1:4, 2:5]
print("Строки 1–3, столбцы 2–4:\n", middle_block, "\nshape:", middle_block.shape)

bottom_right = matrix[-2:, -2:]
print("Угловой блок 2x2 в правом нижнем углу:\n", bottom_right, "\nshape:", bottom_right.shape)

# ==========================================
# Задание 5. Изменение массива с помощью срезов — 0,4 балла
# ==========================================
print("\n--- Задание 5 ---")
# Примеры из условия
vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9

# Нужна .copy(), потому что без неё changed_hours был бы ссылкой на тот же массив, что и hours,
# и изменения в changed_hours испортили бы исходный массив hours.
changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[::2] = -1
print("changed_hours:", changed_hours)
print("исходный hours:", hours)

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100
print("changed_matrix:\n", changed_matrix)
print("исходная matrix:\n", matrix)

# ==========================================
# Задание 6. Изменение формы — 0,3 балла
# ==========================================
print("\n--- Задание 6 ---")
numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

print("Форма numbers:", numbers.shape)
print("Форма table:", table.shape)
print("Форма transposed:", transposed.shape)

# reshape(3, 4) работает, потому что в numbers 12 элементов и 3 * 4 = 12.
# reshape(5, 3) вызовет ошибку, потому что 5 * 3 = 15 != 12.