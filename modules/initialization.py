from data_access import RECORDS_FILE_PATH

def prelaunch_initialization():
    print("ПРОИЗВОДИТСЯ ИНИЦИАЛИЗАЦИЯ")
    try:
        with open(RECORDS_FILE_PATH, "r") as f:
            records_count = len(f.readlines())

        print(f"В ФАЙЛЕ НАЙДЕНО {records_count} ЗАПИСЕЙ")
    except FileNotFoundError:
        print("ФАЙЛ С ЗАПИСЯМИ НЕ НАЙДЕН, БУДЕТ СОЗДАН ПУСТОЙ ФАЙЛ ЗАПИСЕЙ")
        with open(RECORDS_FILE_PATH, "w"):
            pass

