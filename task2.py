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

def optimize_printing(print_jobs: List[Dict], constraints: Dict, withLogging = False) -> Dict:
    # Sort by priority
    jobs = sorted(print_jobs, key=lambda x: (x["priority"]))

    if withLogging:
        print("Відсортовано:")
        for job in jobs:
            # short single-line summary
            print(f"{job['id']} pr={job['priority']} t={job['print_time']} v={job['volume']}")

    groups: List[List[Dict]] = [[]]
    group_volumes: List[float] = [0]
    group_counts: List[int] = [0]

    for job in jobs:
        job_volume = job["volume"]
        
        if (
            group_volumes[-1] + job_volume <= constraints["max_volume"]
            and group_counts[-1] + 1 <= constraints["max_items"]
        ):
            # fits constraints
            groups[-1].append(job)
            group_volumes[-1] += job_volume
            group_counts[-1] += 1
        else:
            # start new group
            groups.append([job])
            group_volumes.append(job_volume)
            group_counts.append(1)

    # final order & total time
    print_order = []
    total_time = 0
    for g in groups:
        max_from_group_time = max(j["print_time"] for j in g)
        total_time += max_from_group_time
        print_order.extend([j["id"] for j in g])

    return {
        "print_order": print_order,
        "total_time": total_time
    }


# Тести
def test_printing_optimization():
    # Тест 1: однаковий пріоритет
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    # Тест 2: різні пріоритети
    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}
    ]

    # Тест 3: перевищення обмежень
    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {"max_volume": 300, "max_items": 2}

    print("Тест 1:")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Порядок: {result1['print_order']}")
    print(f"Час: {result1['total_time']} хв")

    print("\nТест 2:")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Порядок: {result2['print_order']}")
    print(f"Час: {result2['total_time']} хв")

    print("\nТест 3:")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Порядок: {result3['print_order']}")
    print(f"Час: {result3['total_time']} хв")


if __name__ == "__main__":
    test_printing_optimization()
