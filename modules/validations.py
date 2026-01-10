from data_access import Fields


def validate_gos_number(number_str: str):
    """
    Проверяет корректность формата регистрационного номера.
    Формат: X999XX (буква, 3 цифры, 2 буквы).

    :param number_str: Строка с номером для проверки
    :return: Сообщение об ошибке или None если валидно
    """
    if len(number_str) != 6:
        return "Неверный формат гос номера"

    valid_chars = ["A", "B", "E", "K", "M", "H", "O", "R", "S", "T", "U", "X"]

    if (number_str[0] not in valid_chars
            and number_str[1:4].isdigit()
            and number_str[4] not in valid_chars and number_str[5] not in valid_chars):
        return "Неверный формат гос номера"

    return None


def validate_production_year(prod_year_str: str):
    """
    Проверяет формат года производства.

    :param prod_year_str: Строка с годом производства
    :return: Сообщение об ошибке или None если валидно
    """
    if len(prod_year_str) != 4 and not prod_year_str.isdigit():
        return "Неверный формат года производства"

    return None


def validate_account_year(prod_year_str: str, account_year_str: str):
    """
    Проверяет формат года постановки на учёт и соответствие году производства.

    :param prod_year_str: Строка с годом производства
    :param account_year_str: Строка с годом постановки на учёт
    :return: Сообщение об ошибке или None если валидно
    """
    if len(account_year_str) != 4 and not account_year_str.isdigit():
        return "Неверный формат года постановки на учёт"

    if validate_production_year(prod_year_str) is None:
        if int(prod_year_str) > int(account_year_str):
            return "Год создания не может быть больше года постановки на учёт"

    return None


def validate_engine_volume(power_str: str):
    """
    Проверяет корректность формата объёма двигателя.

    :param power_str: Строка с объёмом двигателя
    :return: Сообщение об ошибке или None если валидно
    """
    try:
        power = float(power_str)
        if power < 0.0:
            raise ValueError
    except ValueError:
        return "Неверный формат объёма двигателя"

    return None


def validate_record(record_fields: list[str]) -> list[str]:
    """
    Выполняет валидацию всех полей записи.

    :param record_fields: Список значений полей записи
    :return: Список сообщений об ошибках (пустой если ошибок нет)
    """
    errors = []

    if (error_message := validate_gos_number(record_fields[Fields.REG_NUMBER])) is not None:
        errors.append(error_message)

    if (error_message := validate_engine_volume(record_fields[Fields.ENGINE_VOLUME])) is not None:
        errors.append(error_message)

    if (error_message := validate_production_year(record_fields[Fields.PRODUCTION_YEAR])) is not None:
        errors.append(error_message)

    if (error_message := validate_account_year(record_fields[Fields.PRODUCTION_YEAR],
                                               record_fields[Fields.ACCOUNT_YEAR])) is not None:
        errors.append(error_message)

    return errors