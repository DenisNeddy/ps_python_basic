# RUB_WORDS = {"руб", "рубль", "рубля", "рублей"}
# KOP_WORDS = {"к", "коп", "копеек", "коп."}

# data = input()
# parts = data.strip().lower().split()
# result = ""
# if not parts:
#     print("Некорректный формат суммы")

# if len(parts) == 4:
#     if parts[0].isdigit() and parts[1] in RUB_WORDS and parts[2].isdigit() and parts[3] in KOP_WORDS and int(parts[2]) <= 99:
#         kop = int(parts[2])
#         result = f"{parts[0]}.{kop:02d} ₽"
#     else:
#         print("Некорректный формат суммы")
#     print(result)
# elif len(parts) == 2:
    
#     if parts[0].isdigit() and parts[1] in RUB_WORDS:
#         result = parts[0] + ".00 ₽"
#         print(result)
#     else:
#         print("Некорректный формат суммы")
# else:
#     print("Некорректный формат суммы")
    

count = 0
while True:
    ALLOWED = ('1','2','3','4','5')
    print("Добро пожаловать в меню")
    print("Введите число от 1 до 5 чтобы выбрать нужный пункт")
    print("1 - Добавить рассходы введите")
    print("2 - Показать все расходы")
    print("3 - Показать сумму среднего расхода")
    print("4 - Удалить расход по номеру")
    print("5 - Выход")
    answer = input("Введите номер пункта: ")
    if answer not in ALLOWED:
        print("Нет такого пункта")
        break
    if answer == '5':
        print("Выход из программы")
        break