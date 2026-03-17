# main.py
import random
import time

# Генерируем тестовые данные
"""
Или сначала задаём размер массива для случайного выбора -->
N = 10000 
"""
mass = [random.uniform(-1000, 1000) for _ in range(10000)]

# Или после создания списка фиксируем размер
n = len(mass)
# дальше используем n

# ─── Создаём функции сортировки ────
#--------------------------------------
# 1. Пузырьковая сортировка
#--------------------------------------
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(len(arr) - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

#--------------------------------------
# 2. Быстрая сортировка
#--------------------------------------
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if  x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

#--------------------------------------
# 3. Сортировка вставками
#--------------------------------------
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

#--------------------------------------
# 4. Сортировка выбором
#--------------------------------------
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

# --------------------------------------
# 5.1 Сортировка слиянием
# --------------------------------------
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

#--------------------------------------
# 5.2 Сортировка слиянием
#--------------------------------------
"""Слияние двух отсортированных списков"""
def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

#--------------------------------------
# 6. Сортировка кучи
#--------------------------------------
"""Просеивание вниз для построения/поддержания кучи"""
def heapify(arr, n, i):
    largest = i          # Изначально считаем текущий узел максимальным
    left = 2 * i + 1
    right = 2 * i + 2

    # Сравниваем с левым потомком
    if left < n and arr[left] > arr[largest]:
        largest = left

    # Сравниваем с правым потомком
    if right < n and arr[right] > arr[largest]:
        largest = right

    # Если максимум не корень — меняем и продолжаем heapify
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def heap_sort(arr):
    n = len(arr)

    # Построение максимальной кучи
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # Один за другим извлекаем элементы из кучи
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]   # Перемещаем максимум в конец
        heapify(arr, i, 0)              # Восстанавливаем кучу на уменьшенном массиве

    return arr

#--------------------------------------
# 6. Сортировка Шелла
#--------------------------------------
def shell_sort(arr):
    n = len(arr)
    gap = n // 2

    while gap > 0:
        # Сортировка вставками для каждого gap
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = temp
        gap //= 2
    return arr

# ─── Выводим результаты ───────
# ─── Тестируем алгоритмы ───────

#--------------------------------------
# 7. Замер времени
#--------------------------------------
def measure_time(func, arr):
    arr_copy = arr.copy()
    start = time.perf_counter()
    func(arr_copy)
    end = time.perf_counter()
    return end - start

# ─── Проверка корректности сортировки ────────────
def is_sorted(arr):
    return all(arr[i] <= arr[i + 1] for i in range(len(arr) - 1))

# ─── Тестирование ─────────────
print(f"Тестируем на массиве из {n:,} элементов\n")

algorithms = [
    ("Bubble", bubble_sort),
    ("Insertion", insertion_sort),
    ("Selection", selection_sort),
    ("Shell", shell_sort),
    ("Heap", heap_sort),
    ("Quick (list)", quick_sort),
    ("Merge", merge_sort),
    ("sorted()", sorted),
]

for name, func in algorithms:
    copy = mass.copy()
    sorted_arr = func(copy)
    correct = is_sorted(sorted_arr)
    t = measure_time(func, mass)
    print(f"{name:12}   ok={correct}   {t:8.4f} сек")

# Выводим результаты
print("\nПримечание:")
print("• Bubble, Insertion, Selection — очень медленные на 50k элементах")
print("• Quick и Merge — используют дополнительную память")
print("• Shell и Heap — хороший баланс скорости и памяти")
print("• sorted() — почти всегда быстрее всех (Timsort)")












