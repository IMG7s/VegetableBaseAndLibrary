from typing import Final
import csv
import os

RESET: Final = "\033[0m"
BLUE: Final = "\033[34m"
GREEN: Final = "\033[32m"
WHITE: Final = "\033[37m"
YELLOW: Final = "\033[33m"
RED: Final = "\033[31m"
SEPARATION: Final = '\n\n\n' + '.' * 90 + '\n\n\n'
CSV_FILE: Final = "library.csv"

library = {
    "Война и мир": {
        "author": "Л. Толстой",
        "year": 1869,
        "ratings": [5, 4, 5]
    },
    "Преступление и наказание": {
        "author": "Ф. Достоевский",
        "year": 1866,
        "ratings": [5, 5, 4]
    }
}

def menu():
    print(SEPARATION)
    print(f"{BLUE}Library Management System{RESET}\n")
    print(f"{GREEN}1.{RESET} {WHITE}Добавить книгу (название, автор, год, список оценок читателей){RESET}")
    print(f"{GREEN}2.{RESET} {WHITE}Показать все книги{RESET}")
    print(f"{GREEN}3.{RESET} {WHITE}Найти книгу по названию{RESET}")
    print(f"{GREEN}4.{RESET} {WHITE}Удалить книгу{RESET}")
    print(f"{GREEN}5.{RESET} {WHITE}Добавить новую оценку книге{RESET}")
    print(f"{GREEN}6.{RESET} {WHITE}Вывести список книг, выпущенных после определённого года{RESET}")
    print(f"{GREEN}7.{RESET} {WHITE}Показать все книги с рейтингом выше определённого порога{RESET}")
    print(f"{GREEN}8.{RESET} {WHITE}Экспортировать книги в CSV-вид (название;автор;год;оценки){RESET}")
    print(f"{GREEN}9.{RESET} {WHITE}Импортировать книги из CSV{RESET}")
    print(f"{GREEN}0.{RESET} {RED}Выход{RESET}")
    choice = input(f"\n{YELLOW}Введите номер действия: {RESET}")
    return choice

def addBook():
    print(SEPARATION)
    print("...Добавление книги...")
    title = input("Название: ").strip()
    if not title:
        print(f"{RED}Название не может быть пустым!{RESET}")
        return
    if title in library:
        print(f"{RED}Книга с таким названием уже существует!{RESET}")
        return
    author = input("Автор: ").strip()
    if not author:
        print(f"{RED}Автор не может быть пустым!{RESET}")
        return
    while True:
        year = input("Год: ").strip()
        try:
            year_int = int(year)
            if year_int < 0:
                print(f"{RED}Год не может быть отрицательным!{RESET}")
                continue
            break
        except ValueError:
            print(f"{RED}Введите корректный год!{RESET}")
    while True:
        ratings = input("Оценки (через запятую, максимум 5): ").strip()
        if not ratings:
            ratings_list = []
            break
        try:
            ratings_list = [int(r.strip()) for r in ratings.split(',') if r.strip()]
            if not all(1 <= r <= 5 for r in ratings_list):
                print(f"{RED}Оценки должны быть целыми числами от 1 до 5!{RESET}")
                continue
            break
        except ValueError:
            print(f"{RED}Оценки должны быть целыми числами!{RESET}")
    library[title] = {'author': author, 'year': year_int, 'ratings': ratings_list}
    print(f"{GREEN}Книга '{title}' добавлена.{RESET}")

def showAllBooks():
    print(SEPARATION)
    print("...Все книги...")
    if not library:
        print(f"{RED}Нет книг в библиотеке.{RESET}")
    else:
        for title, info in library.items():
            print(f"Название: {title}, Автор: {info['author']}, Год: {info['year']}, Оценки: {info['ratings']}")

def findBookByTitle():
    print(SEPARATION)
    print("...Поиск книги по названию...")
    title = input("Введите название книги: ").strip()
    for t, info in library.items():
        if t.lower() == title.lower():
            print(f"Название: {t}, Автор: {info['author']}, Год: {info['year']}, Оценки: {info['ratings']}")
            break
    else:
        print(f"{YELLOW}Книга '{title}' не найдена.{RESET}")

def deleteBook():
    print(SEPARATION)
    print("...Удаление книги...")
    title = input("Введите название книги для удаления: ").strip()
    if title in library:
        del library[title]
        print(f"{GREEN}Книга '{title}' удалена.{RESET}")
    else:
        print(f"{RED}Книга '{title}' не найдена.{RESET}")

def addNewRating():
    print(SEPARATION)
    print("...Добавление новой оценки книге...")
    title = input("Введите название книги: ").strip()
    if title not in library:
        print(f"{RED}Книга '{title}' не найдена.{RESET}")
        return
    while True:
        rating = input("Введите новую оценку (1-5): ").strip()
        try:
            rating_int = int(rating)
            if 1 <= rating_int <= 5:
                library[title]['ratings'].append(rating_int)
                print(f"{GREEN}Оценка {rating_int} добавлена к книге '{title}'.{RESET}")
                break
            else:
                print(f"{RED}Оценка должна быть от 1 до 5!{RESET}")
        except ValueError:
            print(f"{RED}Оценка должна быть целым числом!{RESET}")

def showBooksAfterYear():
    print(SEPARATION)
    print("...Книги, выпущенные после определённого года...")
    while True:
        year = input("Введите год: ").strip()
        try:
            year_int = int(year)
            break
        except ValueError:
            print(f"{RED}Введите корректный год!{RESET}")
    found = False
    for title, info in library.items():
        if info['year'] > year_int:
            print(f"Название: {title}, Автор: {info['author']}, Год: {info['year']}, Оценки: {info['ratings']}")
            found = True
    if not found:
        print(f"{YELLOW}Нет книг, выпущенных после {year_int}.{RESET}")

def showBooksAboveRating():
    print(SEPARATION)
    print("...Книги с рейтингом выше определённого порога...")
    while True:
        threshold = input("Введите порог рейтинга (1-5): ").strip()
        try:
            threshold_float = float(threshold)
            if 1 <= threshold_float <= 5:
                break
            else:
                print(f"{RED}Порог должен быть от 1 до 5!{RESET}")
        except ValueError:
            print(f"{RED}Порог должен быть числом!{RESET}")
    found = False
    for title, info in library.items():
        ratings = info['ratings']
        if ratings:
            average = sum(ratings) / len(ratings)
            if average > threshold_float:
                print(f"Название: {title}, Автор: {info['author']}, Год: {info['year']}, Средний рейтинг: {average:.2f}")
                found = True
    if not found:
        print(f"{YELLOW}Нет книг с рейтингом выше {threshold_float}.{RESET}")

def exportToCSV():
    print(SEPARATION)
    print("...Экспорт книг в CSV...")
    try:
        with open(CSV_FILE, "w", newline='') as f:
            writer = csv.writer(f, delimiter=';')
            for title, info in library.items():
                ratings_str = ','.join(map(str, info['ratings']))
                writer.writerow([title, info['author'], info['year'], ratings_str])
    except Exception as e:
        print(f"{RED}Ошибка при экспорте: {e}{RESET}")
    else:
        print(f"{GREEN}Экспорт завершён успешно!{RESET}")
    finally:
        print(f"{YELLOW}Файл: {CSV_FILE}{RESET}")

def importFromCSV():
    print(SEPARATION)
    print("...Импорт книг из CSV...")
    if not os.path.exists(CSV_FILE):
        print(f"{RED}Файл {CSV_FILE} не найден!{RESET}")
        return
    try:
        with open(CSV_FILE, "r") as f:
            reader = csv.reader(f, delimiter=';')
            count = 0
            for row in reader:
                if len(row) < 4:
                    continue
                title, author, year, ratings_str = row
                try:
                    year_int = int(year)
                    ratings_list = [int(r) for r in ratings_str.split(',') if r]
                    ratings_list = [r for r in ratings_list if 1 <= r <= 5]
                except ValueError:
                    continue
                library[title] = {'author': author, 'year': year_int, 'ratings': ratings_list}
                count += 1
    except Exception as e:
        print(f"{RED}Ошибка при импорте: {e}{RESET}")
    else:
        print(f"{GREEN}Импортировано книг: {count}{RESET}")
    finally:
        print(f"{YELLOW}Файл: {CSV_FILE}{RESET}")

def quitChoice():
    print(SEPARATION)
    print("Выход из программы. До свидания!")

def invalidChoice():
    print(SEPARATION)
    print(f"{YELLOW}Неверный выбор. Пожалуйста, попробуйте снова.{RESET}")

def main():
    actions = {
        '1': addBook,
        '2': showAllBooks,
        '3': findBookByTitle,
        '4': deleteBook,
        '5': addNewRating,
        '6': showBooksAfterYear,
        '7': showBooksAboveRating,
        '8': exportToCSV,
        '9': importFromCSV,
        '0': quitChoice
    }
    while True:
        choice = menu()
        action = actions.get(choice, invalidChoice)
        if action == quitChoice:
            quitChoice()
            break
        else:
            action()

if __name__ == "__main__":
    main()