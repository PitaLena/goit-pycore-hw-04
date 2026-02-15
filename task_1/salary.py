from pathlib import Path


def total_salary(path):
    total = 0
    count = 0

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                name, salary = line.strip().split(",")
                total += float(salary)
                count += 1

        average = total / count if count > 0 else 0
        return total, average

    except FileNotFoundError:
        print("Файл не знайдено.")
        return 0, 0
    except Exception as e:
        print(f"Помилка: {e}")
        return 0, 0


if __name__ == "__main__":
    file_path = Path(__file__).parent / "salary_file.txt"
    
    total, average = total_salary(file_path)
    print(f"Загальна сума зарплат: {total}")
    print(f"Середня зарплата: {average}")