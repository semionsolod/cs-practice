import csv
from datetime import datetime
from pathlib import Path

CONSOLES = (
    "DS", "PSP", "X360", "Wii", "PS3", "3DS", "PSV",
    "WiiU", "PS4", "XOne", "NS", "PS5", "XS",
)


def parse_month(text):
    """Преобразует строку вида 'Nov 2004' в дату."""
    return datetime.strptime(text.strip(), "%b %Y")


def read_sales(path):
    """Читает CSV и возвращает список словарей с датами и продажами."""
    records = []

    with Path(path).open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            month = parse_month(row["month"])
            record = {
                "month": month,
                "month_label": row["month"],
                "year": month.year,
                "calendar_month": month.month,
            }

            for console in CONSOLES:
                value = row[console].strip()
                record[console] = int(value) if value else None

            records.append(record)

    return records
