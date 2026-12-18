
import sys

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
    # if len(sys.argv) != 2:
    #     exit()
    # if sys.argv[1] not in ("sort", "filter"):
    #     print("Запрос не корректный")
    #     exit() 
    if sys.argv[1] == "sort":
        if sys.argv[2] == "book":
            sorted_items = sorted(books.items(), key=lambda item: item[0])
        elif sys.argv[2] == "author":
            sorted_items = sorted(books.items(), key=lambda item: item[1])
        else:
            print("не верная команда")
            exit()
        print(list(map(lambda a: f"{a[0]} - {a[1]}", sorted_items)))
        
    if sys.argv[1] == "filter":     
        filtered_books = list(filter(lambda b: b[1] == sys.argv[2], books.items()))
        mapped = list(map(lambda b: f"{b[0]} - {b[1]}", filtered_books))
        print(mapped)


if __name__ == "__main__":
    main()