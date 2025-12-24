import msvcrt
import os

def clear():
    os.system("cls")

def get_key():
    key = msvcrt.getch()
    if key == b'\xe0':
        return msvcrt.getch()
    return key

def highlight(text):
    return f"\033[7m{text}\033[0m"

def draw_menu(items, selected):
    for i, item in enumerate(items):
        if i == selected:
            print(f"[ {highlight(item)} ]", end=" ")
        else:
            print(f"[ {item} ]", end=" ")
    print()

def menu(items):
    selected = 0
    while True:
        clear()
        draw_menu(items, selected)
        key = get_key()

        if key == b'M':  # →
            selected = (selected + 1) % len(items)
        elif key == b'K':  # ←
            selected = (selected - 1) % len(items)
        elif key == b'\r':
            return selected

def main():
    while True:
        choice = menu(

            ["СОРТИРОВКИ", "РАБОТА С ФАЙЛОМ БД", "ВЫХОД"]
        )

        if choice == 0:
            sort_menu()
        elif choice == 1:
            clear()
            print("Работа с БД (заглушка)")
            input("\nНажмите Enter...")
        else:
            break

def sort_menu():
    while True:
        choice = menu(

            ["ВАРИАНТ 1", "ВАРИАНТ 2", "ВЕРНУТЬСЯ В ГЛАВНОЕ МЕНЮ", "ВЫХОД"]
        )

        if choice == 0:
            clear()
            print("Выбран вариант 1")
            input("\nEnter...")
        elif choice == 1:
            clear()
            print("Выбран вариант 2")
            input("\nEnter...")
        elif choice == 2:
            return
        else:
            exit()

main()