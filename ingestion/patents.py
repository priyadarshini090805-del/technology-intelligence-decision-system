import random

def fetch_patents(technology: str, start_year: int, end_year: int):
    data = []
    base = random.randint(2, 4)

    for year in range(start_year, end_year + 1):
        growth = (year - start_year) // 3
        patents = max(0, base + growth + random.randint(0, 3))

        data.append({
            "year": year,
            "patents": patents,
            "citations": patents * random.randint(1, 5),
            "assignees": max(1, patents // 2)
        })

    return data
