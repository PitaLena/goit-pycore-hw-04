from pathlib import Path

def get_cats_info(path: str) -> list[dict]:
    cats = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                cat_id, name, age = line.strip().split(",")

                cats.append({
                    "id": cat_id,
                    "name": name,
                    "age": age
                })

        return cats

    except FileNotFoundError:
        print("Файл не знайдено.")
        return []
    except ValueError:
        print("Помилка у форматі даних")
        return []


if __name__ == "__main__":
    current_dir = Path(__file__).parent
    file_path = current_dir / "cats_file.txt"

    cats_info = get_cats_info(file_path)
    print(cats_info)