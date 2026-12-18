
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
    if sys.argv[1] == "sort":
        if sys.argv[2] == "book":
            mapped = list(map(lambda a: f"{a[0]} - {a[1]}", books.items()))
        elif sys.argv[2] == "author":
            mapped = list(map(lambda a: f"{a[1]} - {a[0]}", books.items()))
        else:
            print("не верная команда")
            exit()
        print(sorted(mapped))
    if sys.argv[1] == "filter":
        
        filtered_books = list(filter(lambda b: b[1] == sys.argv[2], books.items()))
        mapped = list(map(lambda b: f"{b[1]} - {b[0]}", filtered_books))
        print(mapped)
        


if __name__ == "__main__":
    main()