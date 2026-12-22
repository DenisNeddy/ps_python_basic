
import sys
class ProgramError(Exception):
        """Базовый класс ошибки программы"""
        pass

class EmptyFilterValueError(ProgramError):
    pass

class WrongCommandError(ProgramError):
    pass

class WrongSortParamError(ProgramError):
    pass

def main():
    books = {
         "Гарри Поттер и философский камень": "Дж. К. Роулинг",
        "Гарри Поттер и Тайная комната": "Дж. К. Роулинг",
        "Гарри Поттер и узник Азкабана": "Дж. К. Роулинг",
        "Гарри Поттер и Кубок огня": "Дж. К. Роулинг",
        "Война и мир": "Л. Н. Толстой",
        "Анна Каренина": "Л. Н. Толстой",
        "Семейное счастье": "Л. Н. Толстой",
        "Мёртвые души": "Н. В. Гоголь",
    }

    if sys.argv[1] != "sort" and sys.argv[1] != "filter":
        raise WrongSortParamError("Не верная команда")


    if sys.argv[1] == "sort":
        if sys.argv[2] == "book":
            sorted_items = sorted(books.items(), key=lambda item: item[0])
        elif sys.argv[2] == "author":
            sorted_items = sorted(books.items(), key=lambda item: item[1])
        else:
            raise WrongSortParamError("Не верный параметр сортировки")
        print(list(map(lambda a: f"{a[0]} - {a[1]}", sorted_items)))
        
    if sys.argv[1] == "filter":  
        if sys.argv[-1] == "filter":
            print(sys.argv[-1])
            raise EmptyFilterValueError("Пустое значение фильтра")

        filtered_books = list(filter(lambda b: b[1] == sys.argv[2], books.items()))
        mapped = list(map(lambda b: f"{b[0]} - {b[1]}", filtered_books))
        print(mapped)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Ошибка: {e}")