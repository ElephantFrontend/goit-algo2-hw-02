from typing import List, Dict
from dataclasses import dataclass

@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int

@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int

def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    # Конвертуємо словники у dataclass
    jobs = [PrintJob(**job) for job in print_jobs]
    printer = PrinterConstraints(**constraints)
    
    # Сортуємо завдання за пріоритетом (від 1 до 3)
    jobs.sort(key=lambda job: job.priority)
    
    total_time = 0
    print_order = []

    # Жадібне групування
    i = 0
    while i < len(jobs):
        current_volume = 0
        current_items = 0
        group = []
        j = i
        
        # Додаємо завдання до групи, поки не перевищені обмеження
        while j < len(jobs):
            job = jobs[j]
            if (current_volume + job.volume <= printer.max_volume and
                current_items + 1 <= printer.max_items):
                group.append(job)
                current_volume += job.volume
                current_items += 1
                jobs[j] = None  # Позначаємо як використане
            j += 1
        
        # Видаляємо використані завдання
        jobs = [job for job in jobs if job is not None]
        
        # Якщо група не порожня — обробляємо її
        if group:
            max_time = max(job.print_time for job in group)
            total_time += max_time
            print_order.extend(job.id for job in group)
    
    return {
        "print_order": print_order,
        "total_time": total_time
    }


# Додайте цей код у той самий файл після основної функції
def test_printing_optimization():
    # Тест 1: Моделі однакового пріоритету
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    # Тест 2: Моделі різних пріоритетів
    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}
    ]

    # Тест 3: Перевищення обмежень об'єму
    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("Тест 1 (однаковий пріоритет):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Порядок друку: {result1['print_order']}")
    print(f"Загальний час: {result1['total_time']} хвилин")

    print("\nТест 2 (різні пріоритети):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Порядок друку: {result2['print_order']}")
    print(f"Загальний час: {result2['total_time']} хвилин")

    print("\nТест 3 (перевищення обмежень):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Порядок друку: {result3['print_order']}")
    print(f"Загальний час: {result3['total_time']} хвилин")

if __name__ == "__main__":
    test_printing_optimization()
