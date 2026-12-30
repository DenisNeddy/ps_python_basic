# работа с JSON
import json
from pathlib import Path

STORAGE_PATH = str(Path(__file__).parent / "storage.json")

def _json_default(obj):
    if isinstance(obj,set):
        return sorted(obj)
    raise TypeError(f"Object of type{type(obj).__name__} is not JSON serializable")


def load(path: str = STORAGE_PATH):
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

def save(orders: list[dict],path: str = STORAGE_PATH):
    
    try:
        data = json.dumps(orders, ensure_ascii=False, indent=2,default=_json_default)
        with open("storage.json", "w", encoding="utf-8") as f:
            f.write(data)
    except (TypeError, OSError) as e:
        print(f"[ERROR] Не удалось сохранить заказы в ({path}): {e}")
        print(e)