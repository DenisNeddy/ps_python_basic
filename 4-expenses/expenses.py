RUB_WORDS = {"руб", "рубль", "рубля", "рублей"}
KOP_WORDS = {"к", "коп", "копеек", "коп."}

data = input()
parts = data.strip().lower().split()
result = ""
if not parts:
    print("Некорректный формат суммы")
elif len(parts) == 2:
    
    if parts[0].isdigit() and parts[1] in RUB_WORDS:
        result = parts[0] + ".00 ₽"
        print(result)
    else:
        print("Некорректный формат суммы")
else:
    if parts[0].isdigit() and parts[1] in RUB_WORDS and parts[2].isdigit() and parts[3] in KOP_WORDS:
        result = parts[0] + "." + parts[2] + " ₽"
    else:
        print("Некорректный формат суммы")
    print(result)
