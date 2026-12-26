"""Практична робота 4. Варіант 20 (файли TF26_1.txt та TF26_2.txt).
Командний проєкт:
  - Тімлід (Дарина Лісовська): частина а) — створення TF26_1.txt
  - Учасник 1 (Софія Подус): частина б) — обробка у TF26_2.txt
  - Учасник 2 (Софія Лисянська): частина в) — виведення TF26_2.txt
"""

# Зауваження (Лисянська Софія):
# 1. У заголовку вказано "Варіант 20", але умова та файли TF26 відповідають
#    варіанту 26.
# 2. create_source_file() не обробляє помилки запису, краще використати with.
from file_utils import open_file

FILE_1 = "TF26_1.txt"
FILE_2 = "TF26_2.txt"


def create_source_file(file_name: str):
    """
    Частина а): створює текстовий файл із рядків латинських букв різної довжини.
    """
    lines = [
        "Hello World",
        "PYTHON Programming Language",

        "Sumy State University",
        "CoMpUtEr ScIeNcE",
        "GitHub Team Work"
    ]

    file = open_file(file_name, "w")
    if file is not None:
        for line in lines:
            file.write(line + "\n")
        file.close()
        print(f"Information was successfully added to {file_name}!")
        print(f"File {file_name} was closed!")


def process_file(source_file: str, target_file: str):
    try:
        with open(source_file, encoding="utf-8") as source:
            text = source.read()
        with open(target_file, "w", encoding="utf-8") as target:
            target.write(text.lower())
    except UnicodeError:
        print("Помилка кодування тексту. Використовуйте UTF-8.")
        return False
    except OSError as error:
        print("Помилка доступу до файлу:", error.filename)
        return False
    print(f"Результат записано у файл {target_file}.")
    return True

def print_file_by_lines(file_name: str):
    """
    Частина в): читає file_name і друкує його вміст по рядках.
    Повертає True, якщо файл успішно прочитано.
    """
    file = open_file(file_name, "r")
    if file is None:
        return False

    try:
        with file:                      # файл закриється автоматично
            lines = file.read().splitlines()
    except UnicodeError:
        print("Помилка кодування тексту. Використовуйте UTF-8.")
        return False
    except OSError as error:
        print("Помилка читання файлу:", error)
        return False

    if not lines:
        print(f"Файл {file_name} порожній.")
    else:
        print(f"Вміст файлу {file_name}:")
        for line in lines:
            print(line)
    print(f"File {file_name} was closed!")
    return True


def main():
    create_source_file(FILE_1)
    # друк виконується лише після успішного оброблення,
    # щоб не показати старий вміст файлу
    if process_file(FILE_1, FILE_2):
        print_file_by_lines(FILE_2)


if __name__ == "__main__":
    main()
