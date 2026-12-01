RUB_WORDS = {"руб", "рубль", "рубля", "рублей"}
KOP_WORDS = {"к", "коп", "копеек", "коп."}

data = input()
parts = data.strip().lower().split()
result = ""
if not parts:
    print("Некорректный формат суммы")

if len(parts) == 4:
    if parts[0].isdigit() and parts[1] in RUB_WORDS and parts[2].isdigit() and parts[3] in KOP_WORDS and int(parts[2]) <= 99:
        kop = "0" + parts[2] if int(parts[2]) < 10 else parts[2]
        result = parts[0] + "." + kop + " ₽"
    else:
        print("Некорректный формат суммы")
    print(result)
elif len(parts) == 2:
    
    if parts[0].isdigit() and parts[1] in RUB_WORDS:
        result = parts[0] + ".00 ₽"
        print(result)
    else:
        print("Некорректный формат суммы")
else:
    print("Некорректный формат суммы")
    
