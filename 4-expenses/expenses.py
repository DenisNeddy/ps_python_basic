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
    return round(total, 2)

def get_average(expenses):
    if len(expenses) == 0:
        return 0
    return round(sum(expenses) / len(expenses), 2)

def validate_expense(value):     
    part = value.strip().lower()   
    try:
        result = float(part)
    except:
        raise ValueError("----ОШИБКА----Не подходящее значение. Используйте числа для значений----") 
    return result
   
def add_expense(expenses, value):
    expenses.append(value)

def delete_expense(expenses, index = 0):
    if not index.isdigit():
        print(f"----ОШИБКА----Неверный формат ввода. Индекс должен быть числом от 0 до {len(expenses) - 1}----")
        return
    index = int(index)
    if index >= len(expenses):
        print(f"----ОШИБКА----Нет такого индекса. Максимальный индекс списка {len(expenses) - 1}----")
        print("-" * 10)
        print("-" * 10)
        return
    print(f"----Элемент {expenses[index]} под индексом {index} удален----")
    print("-" * 10)
    print("-" * 10)
    expenses[:] = expenses[:index] + expenses[index + 1:]

def print_report(expenses):
    print("-" * 10)
    print("-" * 10)
    print(f"----Список трат: {', '.join(str(ex) for ex in expenses) if expenses else 'список пуст'}----")
    print(f"----Общая сумма трат: {get_total(expenses)}₽----")
    print(f"----Средняя стоимость трат: {get_average(expenses)}₽----")
    print("-" * 10)
    print("-" * 10)
while True:
    ALLOWED = ('1','2','3','4','5','6')
    print("Добро пожаловать в меню")
    print("Введите число от 1 до 5 чтобы выбрать нужный пункт")
    print("1 - Добавить рассходы введите")
    print("2 - Показать весь расход")
    print("3 - Показать сумму среднего расхода")
    print("4 - Удалить расход по номеру")
    print("5 - Получить отчет по тратам")
    print("6 - Выход")
    answer = input("Введите номер пункта: ")
    if answer not in ALLOWED:
        print("-" * 10)
        print("-" * 10)
        print("----ОШИБКА----Нет такого пункта----")
        print("-" * 10)
        print("-" * 10)
        continue
    if answer == '1':
        try:
            value = validate_expense(input("Введите сумму траты: "))
        except ValueError as e:
            print("-" * 20)
            print("-" * 20)
            print(e)
            print("-" * 20)
            print("-" * 20)
            continue
        add_expense(expenses, value)
        print("-" * 10)
        print("-" * 10)
    if answer == '2':
        print("-" * 10)
        print("-" * 10)
        print(f"----Общая сумма расхода, составляет: {get_total(expenses)} ₽----")
        print("-" * 10)
        print("-" * 10)
    if answer == '3':
        print("-" * 10)
        print("-" * 10)
        print(f"----Средняя стоимость траты, составляет: {get_average(expenses)} ₽----")
        print("-" * 10)
        print("-" * 10)
    if answer == '4':
        if len(expenses) == 0:
            print("-" * 10)
            print("-" * 10)
            print("----ОШИБКА----Список трат пуст. Нечего удалять----")
            print("-" * 10)
            print("-" * 10)
            continue
        index = input(f"Введите число(Индекс должен быть от 0 до {len(expenses) - 1}): ")
        delete_expense(expenses, index)
        print("-" * 10)
        print("-" * 10)
    if answer == '5':
        print_report(expenses)
    if answer == '6':
        print("Выход из программы")
        break