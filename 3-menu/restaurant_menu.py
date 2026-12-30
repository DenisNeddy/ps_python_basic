# Справочник цен: категория -> блюдо -> цена

MENU = {
    "напиток": {"чай": 50, "кофе": 120, "сок": 90},
    "суп": {"борщ": 250, "щи": 200, "суп-пюре": 280},
    "десерт": {"торт": 300, "мороженое": 150, "фрукты": 180},
}


print("Категории: напиток, суп, десерт")
category = input("Введите категорию: ").strip().lower()

match category:
    case "напиток":
        options = MENU["напиток"]
    case "суп":
        options = MENU["суп"]
    case "десерт":
        options = MENU["десерт"]
    case _:
        print("❌ Такой категории нет.")
        
print(f"Доступные варианты: {', '.join(options)}")
dish = input("Введите блюдо: ").strip().lower()

match dish:
    case "чай" | "кофе" | "сок" if category == "напиток":
        print(f"{dish.capitalize()} - {MENU['напиток'][dish]} руб.")
    case "борщ" | "щи" | "суп-пюре" if category == "суп":
        print(f"{dish.capitalize()} - {MENU['суп'][dish]} руб.")
    case "торт" | "мороженое" | "фрукты" if category == "десерт":
                print(f"{dish.capitalize()} - {MENU['десерт'][dish]} руб.")
    case _:
        print("❌ Такого блюда нет в выбранной категории.")

