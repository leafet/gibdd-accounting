class Fields:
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
    def __init__(self, values: list):
        if len(values) != len(HEADERS):
            raise ValueError("Неверное количество полей")
        self._data = values

    def get(self, field: int):
        return self._data[field]

    def set(self, field: int, value):
        self._data[field] = value

    @property
    def reg_number(self):
        return self._data[Fields.REG_NUMBER]

    @property
    def car_brand(self):
        return self._data[Fields.CAR_BRAND]

    @property
    def fio(self):
        return f"{self._data[Fields.SURNAME]} {self._data[Fields.NAME]} {self._data[Fields.SECOND_NAME]}"

    def to_line(self) -> str:
        return ";".join(map(str, self._data))

    @staticmethod
    def from_line(line: str):
        return GibddRecord(line.strip().split(";"))

def read_gibdd_records() -> list[GibddRecord]:
    """
    Читает записи из файла с данными ГИБДД.

    :return records: Список записей представленных в формате словарей
    """
    records = []

    with open(RECORDS_FILE_PATH, "r") as f:
        for line in f.readlines():
            records.append(GibddRecord.from_line(line))

    return records

def get_record_by_gibdd_number(gos_number_str: str) -> GibddRecord | None:
    for record in read_gibdd_records():
        if record.reg_number == gos_number_str:
            return record

    return None

def add_gibdd_record(record: GibddRecord) -> None:
    """
    Добавляет новую запись в файл с данными ГИБДД.

    :param record:
    :raises ValueError: Если не все обязательные поля присутствуют
    """

    records = read_gibdd_records()

    for r in records:
        if r.reg_number == record.reg_number:
            raise ValueError("Запись с данным гос. номером уже существует")

    with open(RECORDS_FILE_PATH, "a", encoding="utf-8") as f:
        f.seek(0, 2)
        file_size = f.tell()

        if file_size > 0:
            f.write("\n" + record.to_line())
        else:
            f.write(record.to_line())

def delete_gibdd_record(record_to_delete: GibddRecord):
    records = read_gibdd_records()

    with open(RECORDS_FILE_PATH, "w") as f:
        for record in records:
            if record.reg_number != record_to_delete.reg_number:
                f.write(record.to_line() + "\n")

def edit_gibdd_record(reg_number: str, updated_fields: list[str]) -> bool:
    """
    Обновляет запись по госномеру.
    Возвращает True, если запись обновлена.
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