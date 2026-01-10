from data_access import *
from validations import validate_record
from sorts import sort_by_account_year_and_surname, sort_vaz_owners, sort_before_year

class MenuPage:
    MAIN = 0
    SORTS = 1
    INTERACTION = 2

class MenuItem:
    def __init__(self, text: str, action):
        self.text = text
        self.action = action

class Menu:
    def __init__(self):
        self.current_menu = MenuPage.MAIN
        self.program_ended = False

    def run(self):
        while not self.program_ended:
            self.draw_current_menu()

    def go(self, menu_page):
        self.current_menu = menu_page

    def exit(self):
        self.program_ended = True

    def print_separator_line(self, length=60, char="="):
        """
        Печатает разделительную линию для визуального отделения действий
        """
        print(char * length)

    def draw_current_menu(self):
        menus = {
            MenuPage.MAIN: self.main_menu,
            MenuPage.SORTS: self.sorts_menu,
            MenuPage.INTERACTION: self.interaction_menu
        }
        menus.get(self.current_menu, self.main_menu)()

    def draw_menu(self, title: str, items: list[MenuItem]):
        self.print_separator_line()

        print(title)
        print("ДЕЙСТВИЯ")

        for i, item in enumerate(items, start=1):
            print(f"{i} - {item.text}")

        ans = input("ВЫБЕРИТЕ ДЕЙСТВИЕ: ")

        if not ans.isdigit():
            print("НЕКОРРЕКТНЫЙ ВВОД")
            return

        idx = int(ans) - 1
        if 0 <= idx < len(items):
            items[idx].action()
        else:
            print("ТАКОГО ДЕЙСТВИЯ НЕ СУЩЕСТВУЕТ")

    def main_menu(self):
        self.draw_menu(
            "ГЛАВНОЕ МЕНЮ",
            [
                MenuItem("ПЕРЕЙТИ В МЕНЮ ВЗАИМОДЕЙСТВИЯ С БД",
                         lambda: self.go(MenuPage.INTERACTION)),
                MenuItem("ПЕРЕЙТИ В МЕНЮ СОРТИРОВОК",
                         lambda: self.go(MenuPage.SORTS)),
                MenuItem("ВЫЙТИ ИЗ ПРОГРАММЫ",
                         self.exit)
            ]
        )

    def sorts_menu(self):
        self.draw_menu(
            "МЕНЮ СОРТИРОВОК",
            [
                MenuItem("СОРТИРОВКА ПО ГОДУ ПОСТАНОВКИ И ИМЕНИ",
                         lambda: show_sorted_by_account_year_an_name_action()),
                MenuItem("СОРТИРОВКА АВТОВАЗА",
                         lambda: show_sorted_avtovaz_action()),
                MenuItem("СОРТИРОВКА ПЕРЕД ОПРЕДЕЛЁННЫМ ГОДОМ ВЫПУСКА",
                         lambda: show_sorted_before_year_action()),
                MenuItem("ПЕРЕЙТИ В ГЛАВНОЕ МЕНЮ",
                         lambda: self.go(MenuPage.MAIN)),
                MenuItem("ВЫЙТИ ИЗ ПРОГРАММЫ",
                         self.exit)
            ]
        )

    def interaction_menu(self):
        self.draw_menu(
            "МЕНЮ ВЗАИМОДЕЙСТВИЯ",
            [
                MenuItem("ВЫВЕСТИ БД",
                         lambda: print_gibdd_table(read_gibdd_records())),
                MenuItem("ДОБАВИТЬ ЗАПИСЬ",
                         lambda: add_record_action()),
                MenuItem("УДАЛИТЬ ЗАПИСЬ",
                         lambda: delete_record_action()),
                MenuItem("РЕДАКТИРОВАТЬ ЗАПИСЬ",
                         lambda: edit_record_action()),
                MenuItem("ПЕРЕЙТИ В ГЛАВНОЕ МЕНЮ",
                         lambda: self.go(MenuPage.MAIN)),
                MenuItem("ВЫЙТИ ИЗ ПРОГРАММЫ",
                         self.exit)
            ]
        )

def delete_record_action():
    reg_number = input("ВВЕДИТЕ ГОС. НОМЕР ДЛЯ УДАЛЕНИЯ: ").strip()

    if not reg_number:
        print("ГОС. НОМЕР НЕ МОЖЕТ БЫТЬ ПУСТЫМ")
        return

    record_to_delete = get_record_by_gibdd_number(reg_number)

    if record_to_delete is None:
        print("ЗАПИСЬ С ТАКИМ ГОС. НОМЕРОМ НЕ НАЙДЕНА")
        return

    print("НАЙДЕНА СЛЕДУЮЩАЯ ЗАПИСЬ:")
    print_gibdd_table([record_to_delete])

    while True:
        confirm = input("ПОДТВЕРДИТЕ УДАЛЕНИЕ (1 - ДА, 0 - НЕТ): ")
        if confirm in ("0", "1"):
            break
        print("НЕКОРРЕКТНЫЙ ВВОД")

    if confirm == "0":
        print("УДАЛЕНИЕ ОТМЕНЕНО")
        return

    delete_gibdd_record(record_to_delete)

    print("ЗАПИСЬ УСПЕШНО УДАЛЕНА")

def show_sorted_by_account_year_an_name_action():
    records = read_gibdd_records()
    sorted_records = sort_by_account_year_and_surname(records)
    print_gibdd_table(sorted_records)

def show_sorted_avtovaz_action():
    records = read_gibdd_records()
    sorted_records = sort_vaz_owners(records)
    print_gibdd_table(sorted_records)

def show_sorted_before_year_action():
    records = read_gibdd_records()
    try:
        year = int(input("ВВЕДИТЕ ГОД ПРОИЗВОДСТВА: "))
        sorted_records = sort_before_year(records, year)
        print_gibdd_table(sorted_records)
    except ValueError:
        print("НЕВЕРНЫЙ ФОРМАТ ГОДА ПРОИЗВОДСТВА")

def add_record_action():
    record_to_add_fields = []

    print("ВВЕДИТЕ НОВУЮ ЗАПИСЬ")
    for header_number in range(len(HEADERS)):
        if header_number == Fields.SURNAME:
            current_header = input(f"ВВЕДИТЕ ФАМИЛИЮ: ")
            record_to_add_fields.append(current_header)
            continue

        current_header = input(f"ВВЕДИТЕ {HEADERS[header_number]}: ")
        record_to_add_fields.append(current_header)

    errors = validate_record(record_to_add_fields)

    if len(errors) != 0:
        print("В ЗАПИСИ ПРИСУТСТВУЮТ СЛЕДУЮЩИЕ ОШИБКИ")
        print(*errors, sep=" | ")
        return

    print("ПРОВЕРЬТЕ ЗАПИСЬ ДЛЯ ДОБАВЛЕНИЯ")

    record_to_add = GibddRecord(record_to_add_fields)

    print_gibdd_table([record_to_add])

    while True:
        confirm = input("ПОДТВЕРДИТЕ ДОБАВЛЕНИЕ (1 - ДА) (0 - НЕТ): ")
        if confirm in ("0", "1"):
            break
        print("НЕКОРРЕКТНЫЙ ВВОД")

    if confirm == "0":
        print("ДОБАВЛЕНИЕ ОТМЕНЕНО")
        return

    try:
        add_gibdd_record(record_to_add)
    except ValueError as e:
        print(f"ОШИБКА {e}")

    print("ЗАПИСЬ УСПЕШНО ДОБАВЛЕНА")

def edit_record_action():
    reg_number = input("ВВЕДИТЕ ГОС. НОМЕР ДЛЯ РЕДАКТИРОВАНИЯ: ").strip()

    record = get_record_by_gibdd_number(reg_number)
    if record is None:
        print("ЗАПИСЬ НЕ НАЙДЕНА")
        return

    print("ТЕКУЩАЯ ЗАПИСЬ:")
    print_gibdd_table([record])

    print("ВВЕДИТЕ НОВЫЕ ЗНАЧЕНИЯ (ENTER — оставить без изменений)")

    new_fields = []

    for i, header in enumerate(HEADERS):
        if i == 0:
            new_fields.append(record.get(0))
            continue

        old_value = record.get(i)
        value = input(f"{header} [{old_value}]: ").strip()
        new_fields.append(value if value else old_value)

    print("ОБНОМЛЁННАЯ ЗАПИСЬ")
    print_gibdd_table([GibddRecord(new_fields)])

    while True:
        confirm = input("ПОДТВЕРДИТЕ ИЗМЕНЕНИЕ (1 - ДА) (0 - НЕТ): ")
        if confirm in ("0", "1"):
            break
        print("НЕКОРРЕКТНЫЙ ВВОД")

    if confirm == "0":
        print("ИЗМЕНЕНИЕ ОТМЕНЕНО")
        return

    if edit_gibdd_record(reg_number, new_fields):
        print("ЗАПИСЬ УСПЕШНО ОБНОВЛЕНА")
    else:
        print("ОШИБКА РЕДАКТИРОВАНИЯ")

def calc_column_widths(records: list) -> list[int]:
    widths = [len(h) for h in HEADERS]

    for record in records:
        for i in range(len(widths)):
            value_len = len(str(record.get(i)))
            if value_len > widths[i]:
                widths[i] = value_len

    return widths

def print_separator(widths: list[int]):
    line = "+"
    for w in widths:
        line += "-" * (w + 2) + "+"
    print(line)

def print_row(values: list, widths: list[int]):
    row = "|"
    for value, width in zip(values, widths):
        row += f" {str(value).ljust(width)} |"
    print(row)

def print_gibdd_table(records: list[GibddRecord]):

    if not records:
        print("Таблица пуста")
        return

    widths = calc_column_widths(records)

    print_separator(widths)
    print_row(HEADERS, widths)
    print_separator(widths)

    for record in records:
        print_row(record._data, widths)

    print_separator(widths)