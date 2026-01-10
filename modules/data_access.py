class Fields:
    """Константы для индексов полей в записи ГИБДД."""
    REG_NUMBER = 0
    CAR_BRAND = 1
    ENGINE_VOLUME = 2
    SURNAME = 3
    NAME = 4
    SECOND_NAME = 5
    PRODUCTION_YEAR = 6
    ACCOUNT_YEAR = 7


HEADERS = [
    "Регистрационный номер",
    "Бренд машины",
    "Объём двигателя",
    "Фамилия",
    "Имя",
    "Отчество",
    "Год производства",
    "Год постановки на учёт"
]


RECORDS_FILE_PATH = "gibdd_records.txt"


class GibddRecord:
    """
    Представляет запись о владельце автомобиля в базе ГИБДД.

    Attributes:
        _data: Данные записи
    """
    def __init__(self, values: list):
        """
        Инициализирует запись ГИБДД.

        :param values: Список значений полей записи
        :raises ValueError: Если количество полей не соответствует ожидаемому
        """
        if len(values) != len(HEADERS):
            raise ValueError("Неверное количество полей")
        self._data = values

    def get(self, field: int):
        """
       Возвращает значение поля по индексу.

       :param field: Индекс поля (из класса Fields)
       :return: Значение поля
       """
        return self._data[field]

    def set(self, field: int, value):
        """
        Устанавливает значение поля.

        :param field: Индекс поля (из класса Fields)
        :param value: Новое значение
        """
        self._data[field] = value

    @property
    def reg_number(self):
        """Возвращает регистрационный номер автомобиля."""
        return self._data[Fields.REG_NUMBER]

    @property
    def car_brand(self):
        """Возвращает бренд автомобиля."""
        return self._data[Fields.CAR_BRAND]

    @property
    def fio(self):
        """Возвращает полное ФИО владельца."""
        return f"{self._data[Fields.SURNAME]} {self._data[Fields.NAME]} {self._data[Fields.SECOND_NAME]}"

    def to_line(self) -> str:
        """
       Преобразует запись в строку для сохранения в файл.

       :return: Строка с данными, разделёнными точкой с запятой
       """
        return ";".join(map(str, self._data))

    @staticmethod
    def from_line(line: str):
        """
        Создаёт запись из строки файла.

        :param line: Строка с данными из файла
        :return: Объект GibddRecord
        """
        return GibddRecord(line.strip().split(";"))


def read_gibdd_records() -> list[GibddRecord]:
    """
    Читает записи из файла с данными ГИБДД.

    :return records: Список записей GibddRecord
    """
    records = []

    with open(RECORDS_FILE_PATH, "r", encoding="utf-8") as f:
        for line in f.readlines():
            records.append(GibddRecord.from_line(line))

    return records


def get_record_by_gibdd_number(gos_number_str: str) -> GibddRecord | None:
    """
    Ищет запись по регистрационному номеру.

    :param gos_number_str: Регистрационный номер для поиска
    :return: Найденная запись или None
    """
    for record in read_gibdd_records():
        if record.reg_number == gos_number_str:
            return record

    return None


def add_gibdd_record(record: GibddRecord):
    """
    Добавляет новую запись в файл с данными ГИБДД.

    :param record: Запись для добавления
    :raises ValueError: Если запись с таким гос. номером уже существует
    """

    records = read_gibdd_records()

    for r in records:
        if r.reg_number == record.reg_number:
            raise ValueError("Запись с данным гос. номером уже существует")

    with open(RECORDS_FILE_PATH, "a", encoding="utf-8") as f:
        f.seek(0, 2)


        if f.tell() == 0:
            f.write(record.to_line())
        else:
            f.write("\n" + record.to_line())


def delete_gibdd_record(record_to_delete: GibddRecord):
    """
    Удаляет запись из файла.

    :param record_to_delete: Запись для удаления
    """
    records = read_gibdd_records()

    with open(RECORDS_FILE_PATH, "w", encoding="utf-8") as f:
        for record in records:
            if record.reg_number != record_to_delete.reg_number:
                f.write(record.to_line() + "\n")


def edit_gibdd_record(reg_number: str, updated_fields: list[str]) -> bool:
    """
    Обновляет запись по регистрационному номеру.

    :param reg_number: Регистрационный номер записи для обновления
    :param updated_fields: Список новых значений полей
    :return: True если запись обновлена, False если не найдена
    """

    records = read_gibdd_records()
    updated = False

    with open(RECORDS_FILE_PATH, "w", encoding="utf-8") as f:
        for record in records:
            if record.reg_number == reg_number:
                new_record = GibddRecord(updated_fields)
                f.write(new_record.to_line() + "\n")
                updated = True
            else:
                f.write(record.to_line() + "\n")

    return updated