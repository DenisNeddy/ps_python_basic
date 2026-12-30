# работа с JSON
import json

def load(path: str):
    try:
        with open(path, "r", encoding="utf-8") as f:
            raw = json.load(f)

    except FileNotFoundError:
        print(f"[WARN] Файл с именем - ({path}) не найден")
        return []
    except json.JSONDecodeError as e:
        print(f"[WARN] Поврежденный JSON({path}): {e}")
        return []
    return raw

def save(orders: list[dict]):
    try:
        with open("storage.json", "w", encoding="utf-8") as f:
            json.dump(orders,f, ensure_ascii=False, indent=2)
    except Exception as e:
        print("Что то пошло не так")
        print(e)