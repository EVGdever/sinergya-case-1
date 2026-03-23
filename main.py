import datetime

WEEKDAYS_NAME = (
    "понедельник",
    "вторник",
    "среда",
    "четверг",
    "пятница",
    "суббота",
    "воскресенье",
)


def get_weekday(day, month, year):
    d = datetime.date(year, month, day)
    return WEEKDAYS_NAME[d.weekday()]

def is_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

def get_age(day, month, year):
    today = datetime.date.today()
    age = today.year - year
    if (today.month, today.day) < (month, day):
        age -= 1
    return age


DIGIT_ASCII = {
    "0": (
        " *** ",
        "*   *",
        "*   *",
        "*   *",
        "*   *",
        "*   *",
        " *** ",
    ),
    "1": (
        "  *  ",
        " **  ",
        "  *  ",
        "  *  ",
        "  *  ",
        "  *  ",
        " *** ",
    ),
    "2": (
        " *** ",
        "*   *",
        "    *",
        "   * ",
        "  *  ",
        " *   ",
        "*****",
    ),
    "3": (
        " *** ",
        "*   *",
        "    *",
        "  ** ",
        "    *",
        "*   *",
        " *** ",
    ),
    "4": (
        "    *",
        "   **",
        "  * *",
        " *  *",
        "*****",
        "    *",
        "    *",
    ),
    "5": (
        "*****",
        "*    ",
        "*    ",
        "**** ",
        "    *",
        "*   *",
        " *** ",
    ),
    "6": (
        " *** ",
        "*   *",
        "*    ",
        "**** ",
        "*   *",
        "*   *",
        " *** ",
    ),
    "7": (
        "*****",
        "    *",
        "   * ",
        "  *  ",
        " *   ",
        " *   ",
        " *   ",
    ),
    "8": (
        " *** ",
        "*   *",
        "*   *",
        " *** ",
        "*   *",
        "*   *",
        " *** ",
    ),
    "9": (
        " *** ",
        "*   *",
        "*   *",
        " ****",
        "    *",
        "*   *",
        " *** ",
    ),
}

def print_stars(date_str):
    for row in range(len(DIGIT_ASCII["0"])):
        line_parts = []
        for i, ch in enumerate(date_str):
            if ch.isdigit():
                line_parts.append(DIGIT_ASCII[ch][row])
                if i + 1 < len(date_str) and date_str[i + 1].isdigit():
                    line_parts.append(" " * 1)
            elif ch == " ":
                line_parts.append(" " * 3)
            else:
                line_parts.append(" " * 3)
        print("".join(line_parts))


if __name__ == "__main__":
    print("----------------Ввод данных----------------")

    day = int(input("День: "))
    month = int(input("Месяц: "))
    year = int(input("Год: "))

    print("----------------Результат------------------")

    print("День недели:", get_weekday(day, month, year))
    print("Високосный:", is_leap(year))
    print("Возраст:", get_age(day, month, year))

    print("----------------Электронное табло----------")

    print_stars(f"{day:02d} {month:02d} {year:04d}")