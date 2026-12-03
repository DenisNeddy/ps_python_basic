# def validate_expenses(value):    
#     RUB_WORDS = {"руб", "рубль", "рубля", "рублей"}
#     KOP_WORDS = {"к", "коп", "копеек", "коп."}

   
#     parts = value.strip().lower().split()
#     result = ""
#     if not parts:
#         print("Некорректный формат суммы")

#     if len(parts) == 4:
#         if parts[0].isdigit() and parts[1] in RUB_WORDS and parts[2].isdigit() and parts[3] in KOP_WORDS and int(parts[2]) <= 99:
#             kop = int(parts[2])
#             result = f"{parts[0]}.{kop:02d} ₽"
#         else:
#             print("Некорректный формат суммы")
#         return result
#     elif len(parts) == 2:
        
#         if parts[0].isdigit() and parts[1] in RUB_WORDS:
#             result = parts[0] + ".00 ₽"
#             return result
#         else:
#             print("Некорректный формат суммы")
#     else:
#         print("Некорректный формат суммы")
expenses = []
def get_total(expenses):
    total = sum(expenses)
    return f"Общая сумма затрат составляет: {round(total, 2)}₽"

def get_average(expenses):
    return f"Средняя сумма трат, составляет: {round(sum(expenses) / len(expenses), 2)}"

def validate_expense(value):     
    part = value.strip().lower()   
    if not part or not part.isdigit():
        return 0.0   
    return float(part)
   
def add_expense(expenses, value):
    expenses.append(value)

def show_expenses(expenses):
    return expenses

def delete_expense(expenses, index):
    if not index.isdigit():
        print(f"ОШИБКА----Неверный формат ввода. Индекс должен быть числом от 0 до {len(expenses) - 1}----")
        return
    index = int(index)
    if index > len(expenses):
        print(f"ОШИБКА----Нет такого индекса. Максимальный индекс списка {len(expenses) - 1}----")
        return
    print(f"Элемент {expenses[index]} под индексом {index} удален")
    expenses[:] = expenses[:index] + expenses[index + 1:]
while True:
    ALLOWED = ('1','2','3','4','5')
    print("Добро пожаловать в меню")
    print("Введите число от 1 до 5 чтобы выбрать нужный пункт")
    print("1 - Добавить рассходы введите")
    print("2 - Показать весь расход")
    print("3 - Показать сумму среднего расхода")
    print("4 - Удалить расход по номеру")
    print("5 - Выход")
    answer = input("Введите номер пункта: ")
    if answer not in ALLOWED:
        print("ОШИБКА----Нет такого пункта----")
    if answer == '1':
        value = validate_expense(input("Введите сумму траты: "))
        add_expense(expenses, value)
    if answer == '2':
        print(get_total(expenses))
    if answer == '3':
            print(get_average(expenses))
    if answer == '4':
        index = input(f"Введите число(Индекс должен быть от 0 до {len(expenses) - 1}): ")
        delete_expense(expenses, index)
    if answer == '5':
        print("Выход из программы")
        break