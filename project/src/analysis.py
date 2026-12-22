from load_data import CONSOLES
from metadata import CONSOLE_TYPES, GENERATIONS

MONTH_NAMES = (
    "", "Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
    "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь",
)


def monthly_total(record):
    """Возвращает сумму доступных продаж всех консолей за месяц."""
    return sum(record[console] or 0 for console in CONSOLES)


def best_month(records):
    """Находит месяц с наибольшей суммарной продажей."""
    record = max(records, key=monthly_total)
    return record["month_label"], monthly_total(record)


def console_totals(records):
    """Считает суммарные доступные продажи каждой консоли."""
    totals = {console: 0 for console in CONSOLES}

    for record in records:
        for console in CONSOLES:
            totals[console] += record[console] or 0

    return totals


def best_console(records):
    """Находит консоль с наибольшей суммой продаж в датасете."""
    totals = console_totals(records)
    console = max(totals, key=totals.get)
    return console, totals[console]


def yearly_totals(records):
    """Считает продажи всех консолей по годам."""
    totals = {}

    for record in records:
        year = record["year"]
        totals[year] = totals.get(year, 0) + monthly_total(record)

    return totals


def complete_years(records):
    """Возвращает годы, для которых в файле есть все 12 месяцев."""
    counts = {}

    for record in records:
        year = record["year"]
        counts[year] = counts.get(year, 0) + 1

    return [year for year, count in counts.items() if count == 12]


def best_year(records):
    """Находит рекордный год среди полных календарных лет."""
    totals = yearly_totals(records)
    allowed = complete_years(records)
    year = max(allowed, key=lambda item: totals[item])
    return year, totals[year]


def seasonality(records):
    """Считает средние суммарные продажи для каждого календарного месяца."""
    sums = {month: 0 for month in range(1, 13)}
    counts = {month: 0 for month in range(1, 13)}

    for record in records:
        month = record["calendar_month"]
        sums[month] += monthly_total(record)
        counts[month] += 1

    return {month: sums[month] / counts[month] for month in sums}


def best_calendar_month(records):
    """Находит календарный месяц с наибольшими средними продажами."""
    averages = seasonality(records)
    month = max(averages, key=averages.get)
    return MONTH_NAMES[month], averages[month]


def biggest_drop(records):
    """Ищет максимальное снижение между двумя соседними месяцами."""
    best = None

    for console in CONSOLES:
        for index in range(1, len(records)):
            previous = records[index - 1]
            current = records[index]
            before = previous[console]
            after = current[console]

            month_distance = (
                (current["year"] - previous["year"]) * 12
                + current["calendar_month"] - previous["calendar_month"]
            )

            if before is None or after is None or month_distance != 1:
                continue

            difference = after - before

            if best is None or difference < best["difference"]:
                best = {
                    "console": console,
                    "before_month": previous["month_label"],
                    "after_month": current["month_label"],
                    "before": before,
                    "after": after,
                    "difference": difference,
                }

    return best


def compare_consoles(records, first="PS4", second="XOne"):
    """Сравнивает две консоли только в месяцы с данными по обеим."""
    pairs = [
        (record[first], record[second])
        for record in records
        if record[first] is not None and record[second] is not None
    ]

    first_wins = sum(1 for a, b in pairs if a > b)
    second_wins = sum(1 for a, b in pairs if b > a)
    ties = len(pairs) - first_wins - second_wins

    return {
        "months": len(pairs),
        "first_total": sum(a for a, b in pairs),
        "second_total": sum(b for a, b in pairs),
        "first_average": sum(a for a, b in pairs) / len(pairs),
        "second_average": sum(b for a, b in pairs) / len(pairs),
        "first_wins": first_wins,
        "second_wins": second_wins,
        "ties": ties,
        "pairs": pairs,
    }


def console_values(records, console):
    """Возвращает только доступные значения продаж выбранной консоли."""
    return [record[console] for record in records if record[console] is not None]



def period_statistics(records, first_year, last_year):
    """Считает сумму и среднемесячные продажи за выбранные годы."""
    selected = [
        record for record in records
        if first_year <= record["year"] <= last_year
    ]
    total = sum(monthly_total(record) for record in selected)

    return {
        "first_year": first_year,
        "last_year": last_year,
        "months": len(selected),
        "total": total,
        "average": total / len(selected),
    }


def compare_periods(records):
    """Сравнивает полные периоды 2005–2013 и 2014–2023 годов."""
    before = period_statistics(records, 2005, 2013)
    after = period_statistics(records, 2014, 2023)
    change_percent = (after["average"] / before["average"] - 1) * 100

    return {"before": before, "after": after, "change_percent": change_percent}


def generation_totals(records):
    """Считает суммы продаж по поколениям из справочного словаря."""
    totals = {generation: 0 for generation in set(GENERATIONS.values())}

    for record in records:
        for console, generation in GENERATIONS.items():
            totals[generation] += record[console] or 0

    return dict(sorted(totals.items()))


def portable_vs_home(records):
    """Сравнивает портативные и домашние консоли по месяцам."""
    comparisons = []

    for record in records:
        portable_values = [
            record[console] for console in CONSOLES
            if CONSOLE_TYPES[console] == "Портативная"
        ]
        home_values = [
            record[console] for console in CONSOLES
            if CONSOLE_TYPES[console] == "Домашняя"
        ]

        portable_present = any(value is not None for value in portable_values)
        home_present = any(value is not None for value in home_values)

        if not portable_present or not home_present:
            continue

        portable = sum(value or 0 for value in portable_values)
        home = sum(value or 0 for value in home_values)
        comparisons.append({
            "month_label": record["month_label"],
            "month": record["month"],
            "portable": portable,
            "home": home,
            "advantage": portable - home,
        })

    wins = [item for item in comparisons if item["advantage"] > 0]
    largest = max(wins, key=lambda item: item["advantage"]) if wins else None

    return {
        "comparisons": comparisons,
        "compared_months": len(comparisons),
        "wins": wins,
        "win_count": len(wins),
        "first_win": wins[0] if wins else None,
        "last_win": wins[-1] if wins else None,
        "largest_win": largest,
    }


def observation_periods(records):
    """Считает период присутствия и месяцы положительных продаж."""
    periods = {}

    for console in CONSOLES:
        observed = [record for record in records if record[console] is not None]
        first = observed[0]
        last = observed[-1]
        span_months = (
            (last["year"] - first["year"]) * 12
            + last["calendar_month"] - first["calendar_month"] + 1
        )

        periods[console] = {
            "first_month": first["month_label"],
            "last_month": last["month_label"],
            "span_months": span_months,
            "observed_months": len(observed),
            "positive_months": sum(
                1 for record in observed if record[console] > 0
            ),
        }

    return periods


def longest_observation(records):
    """Находит консоль с самым длинным периодом наблюдений."""
    periods = observation_periods(records)
    console = max(
        periods,
        key=lambda item: periods[item]["span_months"],
    )
    return console, periods[console]
