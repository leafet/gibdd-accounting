from data_access import Fields

def validate_gos_number(number_str: str):
    if len(number_str) != 6:
        return "Неверный формат гос номера"

    valid_chars = ["A", "B", "E", "K", "M", "H", "O", "R", "S", "T", "U", "X"]

    if (number_str[0] not in valid_chars
            and number_str[1:4].isdigit()
            and number_str[4] not in valid_chars and number_str[5] not in valid_chars):
        return "Неверный формат гос номера"

    return None

def validate_production_year(prod_year_str: str):
    if len(prod_year_str) != 4 and not prod_year_str.isdigit():
        return "Неверный формат года производства"

    return None

def validate_account_year(prod_year_str: str, account_year_str: str):
    if len(account_year_str) != 4 and not account_year_str.isdigit():
        return "Неверный формат года постановки на учёт"

    if validate_production_year(prod_year_str) is None:
        if int(prod_year_str) > int(account_year_str):
            return "Год создания не может быть больше года постановки на учёт"

    return None

def validate_engine_volume(power_str: str):
    try:
        float(power_str)
    except ValueError:
        return "Неверный формат объёма двигателя"

    return None

def validate_record(record_fields: list[str]) -> list[str]:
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