# Программа "Шахматное соревнование" Основной файл программы, работающий с базой данных участников
# Импорт списка игроков из файла database.py
# players — это список словарей, каждый словарь описывает одного шахматиста
from database import players
# Функция вывода информации об одном участнике
def print_player(player):
    # Выводит информацию об одном участнике соревнований.
    # Аргумент: player — словарь с данными одного шахматиста
    print(
        f"{player['surname']} {player['name']} {player['patronymic']}, "
        f"разряд: {player['rank']}, "
        f"побед: {player['wins']}, "
        f"страна: {player['country']}, "
        f"дата рождения: {player['birth']}"
    )
# Функция вывода всей базы данных
def print_database(db):
    # Выводит на экран всех участников базы данных в том порядке, в котором они хранятся в списке.
    print("\n=== ВСЯ БАЗА УЧАСТНИКОВ ===")
    for i, player in enumerate(db, 1):
        print(f"{i}. ", end="")
        print_player(player)
# Шейкер-сортировка (Cocktail sort)
def shaker_sort(arr, key_func):
    # Реализация алгоритма шейкер-сортировки.
    # Сортировка выполняется "на месте" — исходный список изменяется.
    # Аргументы: arr — список элементов для сортировки, key_func — функция, возвращающая ключ сортировки
    left = 0
    right = len(arr) - 1
    while left < right:
        # Проход слева направо
        for i in range(left, right):
            if key_func(arr[i]) > key_func(arr[i + 1]):
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
        right -= 1
        # Проход справа налево
        for i in range(right, left, -1):
            if key_func(arr[i - 1]) > key_func(arr[i]):
                arr[i], arr[i - 1] = arr[i - 1], arr[i]
        left += 1
# Отчёт 1: все участники. сортировка: разряд по убыванию, фамилия по возрастанию
def report_all(db):
    # Формирует отчёт по всем участникам соревнований.
    # Сортировка: 1) по разряду (по убыванию) 2) по фамилии (по возрастанию)
    data = db.copy()  # Создаём копию базы, чтобы не менять исходный список
    shaker_sort(data, lambda p: (-p["rank"], p["surname"]))  # Сортировка
    print("\n=== ОТЧЁТ 1: ВСЕ УЧАСТНИКИ ===")
    for player in data:
        print_player(player)
# Отчёт 2: участники заданной страны
def report_country(db):
    # Формирует отчёт по участникам заданной страны
    # Обрабатывает повторный ввод, если страна не найдена
    while True:
        country = input("Введите страну: ")
        data = [p for p in db if p["country"].lower() == country.lower()]
        if data:
            shaker_sort(data, lambda p: (-p["wins"], -p["rank"], p["surname"]))  # Сортировка
            print(f"\n=== ОТЧЁТ 2: СТРАНА {country} ===")
            for player in data:
                print_player(player)
            break  # Выход из цикла, если данные найдены
        else:
            print(f"Ошибка: участников из страны '{country}' нет. Попробуйте снова.")
# Отчёт 3: участники с разрядом в заданном диапазоне
def report_rank_range(db):
    # Формирует отчёт по участникам с разрядом в диапазоне [n1, n2]
    # Обрабатывает повторный ввод при ошибке или пустом результате
    while True:
        try:
            n1 = int(input("Введите минимальный разряд: "))
            n2 = int(input("Введите максимальный разряд: "))
            data = [p for p in db if n1 <= p["rank"] <= n2]
            if data:
                shaker_sort(data, lambda p: (-p["rank"], p["surname"]))  # Сортировка
                print(f"\n=== ОТЧЁТ 3: РАЗРЯДЫ {n1}-{n2} ===")
                for player in data:
                    print_player(player)
                break  # Выход из цикла, если данные найдены
            else:
                print(f"Ошибка: участников с разрядом от {n1} до {n2} нет. Попробуйте снова.")
        except ValueError:
            print("Ошибка: необходимо вводить целые числа. Попробуйте снова.")
# Функция вывода главного меню программы
def menu():
    # Отображает пункты меню для пользователя.
    print("""
1 — Показать всю базу
2 — Отчёт: все участники
3 — Отчёт: участники по стране
4 — Отчёт: участники по диапазону разрядов
0 — Выход
""")
# Главная функция программы
def main():
    # Основной цикл программы. Обрабатывает выбор пользователя и вызывает нужные функции
    while True:
        menu()
        choice = input("Выберите пункт меню: ")
        if choice == "1":
            print_database(players)
        elif choice == "2":
            report_all(players)
        elif choice == "3":
            report_country(players)
        elif choice == "4":
            report_rank_range(players)
        elif choice == "0":
            print("Работа программы завершена")
            break
        else:
            print("Некорректный ввод, попробуйте снова")
# Проверка запуска файла напрямую
if __name__ == "__main__":
    main()