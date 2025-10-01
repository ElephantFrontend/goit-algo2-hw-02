def find_min_max(arr):
    # Базовий випадок: якщо масив має один елемент
    if len(arr) == 1:
        return (arr[0], arr[0])
    
    # Базовий випадок: якщо два елементи — просто порівняти
    if len(arr) == 2:
        return (min(arr[0], arr[1]), max(arr[0], arr[1]))
    
    # Розділити масив навпіл
    mid = len(arr) // 2
    left_min_max = find_min_max(arr[:mid])
    right_min_max = find_min_max(arr[mid:])
    
    # Об'єднати результати
    overall_min = min(left_min_max[0], right_min_max[0])
    overall_max = max(left_min_max[1], right_min_max[1])
    
    return (overall_min, overall_max)

arr = [3, 1, 8, -2, 5, 9, 0, 7]
result = find_min_max(arr)
print("Мінімум:", result[0])
print("Максимум:", result[1])
