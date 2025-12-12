import datetime


# Parsing functions section.
# ==========================
def parse_as_date(value: str) -> datetime.date:
    """
    Parse a string into a `datetime.date`.

    Parameters
    ----------
    value : str
        The value to parse.

    Returns
    -------
    datetime.date
    """
    return datetime.datetime.strptime(value, "%d. %m. %Y").date()

def parse_as_boolean(value: str|bool|None) -> bool:
    """
    Parse a string into a `bool` considering
    the following conditions:

    - String ``true``, `1`, `on` or ``yes`` should return ``True``.
    - String ``false``, `0`, `off` or ``no`` should return ``False``.
    - If `value` is `bool`, return as is.
    - If `value` equals `None`, return `False`.

    If there are no matches, always return ``False``.

    Parameters
    ----------
    value : str
        The value to parse.

    Returns
    -------
    bool
    """
    if value == None:
        return False
    elif isinstance(value, str):
        value = value.lower()
    elif isinstance(value, bool):
        return value

    if value == "true" or value == "yes" or value == "1" or value == "on":
        return True
    elif value == "false" or value == "no" or value == "0" or value == "off":
        return False
    else:
        return False

def parse_as_integer(value: str) -> int:
    """
    Parse a string into a `integer`.

    Parameters
    ----------
    value : str
        The value to parse.

    Returns
    -------
    int
    """
    return int(value)
