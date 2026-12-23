"""
Модуль file_utils.py
Містить функцію безпечного відкриття файлів з обробкою винятків try-except.
"""


def open_file(file_name: str, mode: str):
    """Відкриває файл із заданим режимом та обробляє помилки відкриття."""
    try:
        file = open(file_name, mode, encoding="utf-8")
    except OSError as error:
        print(f"File {file_name} wasn't opened! Error: {error}")
        return None
    else:
        print(f"File {file_name} was opened!")
        return file
