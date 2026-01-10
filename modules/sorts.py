from data_access import GibddRecord, Fields


def bubble_sort(records: list, compare) -> list:
    """
    Сортирует список записей методом пузырька.

    :param records: Список записей для сортировки
    :param compare: Функция сравнения двух записей
    :return: Отсортированный список
    """
    arr = records[:]
    n = len(arr)

    for i in range(n - 1):
        for j in range(n - i - 1):
            if compare(arr[j], arr[j + 1]):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


def cmp_by_account_year_and_surname(a: GibddRecord, b: GibddRecord) -> bool:
    """
    Сравнивает записи по году постановки на учёт и фамилии.

    :param a: Первая запись
    :param b: Вторая запись
    :return: True если a должна быть после b
    """
    ay1 = int(a.get(Fields.ACCOUNT_YEAR))
    ay2 = int(b.get(Fields.ACCOUNT_YEAR))

    if ay1 != ay2:
        return ay1 < ay2

    return a.get(Fields.SURNAME) > b.get(Fields.SURNAME)


def sort_by_account_year_and_surname(records: list[GibddRecord]):
    """
    Сортирует записи по году постановки на учёт (возрастание) и фамилии (убывание).

    :param records: Список записей
    :return: Отсортированный список
    """
    return bubble_sort(records, cmp_by_account_year_and_surname)


def cmp_vaz(a: GibddRecord, b: GibddRecord) -> bool:
    """
    Сравнивает записи для сортировки владельцев автомобилей АвтоВАЗ.
    Сортирует по: году производства (возр.), объёму двигателя (убыв.), фамилии (убыв.).

    :param a: Первая запись
    :param b: Вторая запись
    :return: True если a должна быть после b
    """
    py1 = int(a.get(Fields.PRODUCTION_YEAR))
    py2 = int(b.get(Fields.PRODUCTION_YEAR))

    if py1 != py2:
        return py1 < py2

    ev1 = float(a.get(Fields.ENGINE_VOLUME))
    ev2 = float(b.get(Fields.ENGINE_VOLUME))

    if ev1 != ev2:
        return ev1 > ev2

    return a.get(Fields.SURNAME) > b.get(Fields.SURNAME)


def sort_vaz_owners(records: list[GibddRecord]):
    """
    Фильтрует и сортирует владельцев автомобилей АвтоВАЗ.

    :param records: Список всех записей
    :return: Отсортированный список записей с автомобилями АвтоВАЗ
    """
    AVTOVAZ_BRANDS = {
        'Lada', 'Лада', 'ВАЗ', 'Vaz', 'Lada Granta', 'Lada Vesta', 'Lada Kalina',
        'Lada Priora', 'Lada Niva', 'Lada Largus', 'Lada XRAY', 'Lada 4x4',
        'Niva', 'Нива', 'Granta', 'Vesta', 'Kalina', 'Priora', 'Largus'
    }

    vaz = []

    for record in records:
        if record.get(Fields.CAR_BRAND) in AVTOVAZ_BRANDS:
            vaz.append(record)

    return bubble_sort(vaz, cmp_vaz)


def cmp_prod_year_and_brand(a: GibddRecord, b: GibddRecord) -> bool:
    """
    Сравнивает записи по году производства и бренду.

    :param a: Первая запись
    :param b: Вторая запись
    :return: True если a должна быть после b
    """
    py1 = int(a.get(Fields.PRODUCTION_YEAR))
    py2 = int(b.get(Fields.PRODUCTION_YEAR))

    if py1 != py2:
        return py1 < py2

    return a.get(Fields.CAR_BRAND) > b.get(Fields.CAR_BRAND)


def sort_before_year(records: list[GibddRecord], year_limit: int):
    """
    Фильтрует автомобили произведённые до указанного года и сортирует их.

    :param records: Список всех записей
    :param year_limit: Граничный год производства (не включительно)
    :return: Отсортированный список автомобилей произведённых до year_limit
    """
    filtered = []

    for records in records:
        if int(records.get(Fields.PRODUCTION_YEAR)) < year_limit:
            filtered.append(records)

    return bubble_sort(filtered, cmp_prod_year_and_brand)