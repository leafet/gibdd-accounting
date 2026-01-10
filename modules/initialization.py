from data_access import RECORDS_FILE_PATH


def prelaunch_initialization():
    """
    Выполняет предзапускную инициализацию программы.
    Проверяет наличие файла с записями и создаёт его при необходимости.
    """
    print("ПРОИЗВОДИТСЯ ИНИЦИАЛИЗАЦИЯ")
    try:
        with open(RECORDS_FILE_PATH, "r", encoding="utf-8") as f:
            records_count = len(f.readlines())

        print(f"В ФАЙЛЕ НАЙДЕНО {records_count} ЗАПИСЕЙ")
    except FileNotFoundError:
        print("ФАЙЛ С ЗАПИСЯМИ НЕ НАЙДЕН, БУДЕТ СОЗДАН ПУСТОЙ ФАЙЛ ЗАПИСЕЙ")
        with open(RECORDS_FILE_PATH, "w", encoding="utf-8"):
            pass

