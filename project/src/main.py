from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from analysis import (
    MONTH_NAMES,
    best_calendar_month,
    best_console,
    best_month,
    best_year,
    biggest_drop,
    compare_consoles,
    compare_periods,
    complete_years,
    console_totals,
    console_values,
    generation_totals,
    longest_observation,
    observation_periods,
    portable_vs_home,
    seasonality,
    yearly_totals,
)
from load_data import read_sales

PROJECT_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_DIR / "data" / "source.csv"
RESULTS_DIR = PROJECT_DIR / "results"
CHARTS_DIR = PROJECT_DIR / "charts"


def format_number(value):
    """Форматирует число с пробелами между группами разрядов."""
    return f"{value:,.0f}".replace(",", " ")


def save_figure(fig, filename):
    """Сохраняет и закрывает рисунок."""
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / filename, dpi=160, bbox_inches="tight")
    plt.close(fig)


def plot_yearly_sales(records):
    totals = yearly_totals(records)
    years = sorted(complete_years(records))
    values = [totals[year] for year in years]

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(years, values, marker="o")
    ax.set_title("Суммарные продажи консолей по полным годам")
    ax.set_xlabel("Год")
    ax.set_ylabel("Продажи, шт.")
    ax.grid(True)
    ax.set_xticks(years)
    ax.tick_params(axis="x", rotation=45)
    save_figure(fig, "01_yearly_sales.png")


def plot_console_totals(records):
    totals = console_totals(records)
    consoles = list(totals)
    values = list(totals.values())

    fig, ax = plt.subplots(figsize=(12, 5))
    bars = ax.bar(consoles, values)
    ax.bar_label(bars, labels=[format_number(value) for value in values], fontsize=7, rotation=90)
    ax.set_title("Суммарные доступные продажи по консолям")
    ax.set_xlabel("Консоль")
    ax.set_ylabel("Продажи, шт.")
    ax.set_ylim(0, max(values) * 1.18)
    ax.grid(axis="y")
    save_figure(fig, "02_console_totals.png")


def plot_sales_histogram(records, console="NS"):
    values = console_values(records, console)

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(values, bins=10)
    ax.set_title(f"Распределение месячных продаж {console}")
    ax.set_xlabel("Продажи за месяц, шт.")
    ax.set_ylabel("Количество месяцев")
    ax.grid(axis="y")
    save_figure(fig, "03_sales_histogram.png")


def plot_console_scatter(comparison):
    pairs = np.array(comparison["pairs"])
    first = pairs[:, 0]
    second = pairs[:, 1]

    fig, ax = plt.subplots(figsize=(7, 6))
    ax.scatter(first, second, s=45, alpha=0.65)
    ax.set_title("Месячные продажи PS4 и Xbox One")
    ax.set_xlabel("PS4, шт.")
    ax.set_ylabel("Xbox One, шт.")
    ax.grid(True)
    save_figure(fig, "04_ps4_xone_scatter.png")


def plot_seasonality(records):
    averages = seasonality(records)
    months = list(range(1, 13))
    labels = [MONTH_NAMES[month] for month in months]
    values = [averages[month] for month in months]

    fig, ax = plt.subplots(figsize=(11, 5))
    bars = ax.bar(labels, values)
    ax.bar_label(bars, labels=[format_number(value) for value in values], fontsize=8, rotation=90)
    ax.set_title("Сезонность: средние суммарные продажи по календарным месяцам")
    ax.set_xlabel("Календарный месяц")
    ax.set_ylabel("Средние продажи, шт.")
    ax.set_ylim(0, max(values) * 1.18)
    ax.tick_params(axis="x", rotation=45)
    ax.grid(axis="y")
    save_figure(fig, "05_seasonality.png")


def plot_period_comparison(periods):
    before = periods["before"]
    after = periods["after"]
    labels = [
        f"{before['first_year']}–{before['last_year']}",
        f"{after['first_year']}–{after['last_year']}",
    ]
    values = [before["average"], after["average"]]

    fig, ax = plt.subplots(figsize=(7, 5))
    bars = ax.bar(labels, values)
    ax.bar_label(bars, labels=[format_number(value) for value in values])
    ax.set_title("Среднемесячные продажи в двух периодах")
    ax.set_xlabel("Период")
    ax.set_ylabel("Средние продажи за месяц, шт.")
    ax.set_ylim(0, max(values) * 1.18)
    ax.grid(axis="y")
    save_figure(fig, "06_period_comparison.png")


def plot_generation_totals(records):
    totals = generation_totals(records)
    labels = [f"{generation} поколение" for generation in totals]
    values = list(totals.values())

    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(labels, values)
    ax.bar_label(bars, labels=[format_number(value) for value in values])
    ax.set_title("Продажи представленных консолей по поколениям")
    ax.set_xlabel("Поколение")
    ax.set_ylabel("Продажи, шт.")
    ax.set_ylim(0, max(values) * 1.18)
    ax.grid(axis="y")
    save_figure(fig, "07_generation_totals.png")


def plot_portable_vs_home(portable_home):
    comparisons = portable_home["comparisons"]
    months = [item["month"] for item in comparisons]
    portable = [item["portable"] for item in comparisons]
    home = [item["home"] for item in comparisons]

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(months, portable, label="Портативные")
    ax.plot(months, home, label="Домашние")
    ax.set_title("Месячные продажи портативных и домашних консолей")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Продажи, шт.")
    ax.legend()
    ax.grid(True)
    save_figure(fig, "08_portable_vs_home.png")


def plot_observation_periods(records):
    periods = observation_periods(records)
    consoles = list(periods)
    values = [periods[console]["span_months"] for console in consoles]

    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.barh(consoles, values)
    ax.bar_label(bars)
    ax.set_title("Период присутствия консолей в данных")
    ax.set_xlabel("Месяцев от первого до последнего наблюдения")
    ax.set_ylabel("Консоль")
    ax.set_xlim(0, max(values) * 1.12)
    ax.grid(axis="x")
    save_figure(fig, "09_observation_periods.png")


def numpy_report(records, comparison):
    values = np.array(console_values(records, "NS"), dtype=float)
    above_average = values[values > values.mean()]
    table = np.array(comparison["pairs"], dtype=float)

    lines = [
        "NumPy — массив месячных продаж Nintendo Switch:",
        f"Форма массива: {values.shape}",
        f"Среднее: {format_number(values.mean())}",
        f"Максимум: {format_number(values.max())}",
        f"Месяцев с продажами выше среднего: {len(above_average)}",
        "",
        "NumPy — таблица из продаж PS4 и Xbox One:",
        f"Форма таблицы: {table.shape}",
        "Первые три строки и два столбца:",
        str(table[:3, :2]),
    ]
    return lines


def build_answers(records):
    month, month_total = best_month(records)
    console, console_total = best_console(records)
    year, year_total = best_year(records)
    calendar_month, calendar_average = best_calendar_month(records)
    drop = biggest_drop(records)
    comparison = compare_consoles(records)
    averages = seasonality(records)
    periods = compare_periods(records)
    generations = generation_totals(records)
    portable_home = portable_vs_home(records)
    longest_console, longest = longest_observation(records)

    lines = [
        "ПРОДАЖИ ИГРОВЫХ КОНСОЛЕЙ — РЕЗУЛЬТАТЫ АНАЛИЗА",
        "",
        f"Строк наблюдений прочитано: {len(records)}",
        "",
        "1. Месяц с наибольшими суммарными продажами",
        f"{month}: {format_number(month_total)} консолей.",
        "",
        "2. Самая продаваемая консоль по сумме доступных данных",
        f"{console}: {format_number(console_total)} консолей.",
        "",
        "3. Год с наибольшими продажами среди полных лет",
        f"{year}: {format_number(year_total)} консолей.",
        "",
        "4. Календарный месяц с наибольшими средними продажами",
        f"{calendar_month}: в среднем {format_number(calendar_average)} консолей.",
        "",
        "Средние продажи по всем календарным месяцам:",
    ]

    for month_number in range(1, 13):
        lines.append(
            f"{MONTH_NAMES[month_number]}: {format_number(averages[month_number])}"
        )

    lines.extend([
        "",
        "5. Самое резкое снижение между соседними месяцами",
        f"Консоль: {drop['console']}.",
        f"Период: {drop['before_month']} — {drop['after_month']}.",
        f"Продажи до: {format_number(drop['before'])}.",
        f"Продажи после: {format_number(drop['after'])}.",
        f"Изменение: {format_number(drop['difference'])} консолей.",
        "",
        "6. Сравнение среднемесячных продаж до 2014 года и начиная с 2014 года",
        f"Период {periods['before']['first_year']}–{periods['before']['last_year']}: "
        f"{format_number(periods['before']['average'])} консолей в месяц.",
        f"Период {periods['after']['first_year']}–{periods['after']['last_year']}: "
        f"{format_number(periods['after']['average'])} консолей в месяц.",
        f"Изменение среднего значения: {periods['change_percent']:+.1f}%.",
        "",
        "7. Суммарные продажи представленных консолей по поколениям",
        f"7 поколение: {format_number(generations[7])}.",
        f"8 поколение: {format_number(generations[8])}.",
        f"9 поколение: {format_number(generations[9])}.",
        "",
        "8. Месяцы, когда портативные консоли продавались лучше домашних",
        f"Месяцев с данными по обеим группам: {portable_home['compared_months']}.",
        f"Портативные продавались лучше в {portable_home['win_count']} месяцах.",
        f"Первый такой месяц: {portable_home['first_win']['month_label']}.",
        f"Последний такой месяц: {portable_home['last_win']['month_label']}.",
        f"Максимальное преимущество: {portable_home['largest_win']['month_label']}, "
        f"{format_number(portable_home['largest_win']['advantage'])} консолей.",
        "Nintendo Switch в этом сравнении не участвует, так как отнесена к гибридным.",
        "",
        "9. Самый длинный период присутствия консоли в данных",
        f"Консоль: {longest_console}.",
        f"Период: {longest['first_month']} — {longest['last_month']}.",
        f"Длительность: {longest['span_months']} месяцев.",
        f"Месяцев с положительными продажами: {longest['positive_months']}.",
        "",
        "10. Дополнительно. Сравнение PS4 и Xbox One",
        f"Общих месяцев с данными: {comparison['months']}.",
        f"Сумма PS4: {format_number(comparison['first_total'])}.",
        f"Сумма Xbox One: {format_number(comparison['second_total'])}.",
        f"Среднее PS4: {format_number(comparison['first_average'])}.",
        f"Среднее Xbox One: {format_number(comparison['second_average'])}.",
        f"PS4 продавалась лучше в {comparison['first_wins']} месяцах.",
        f"Xbox One продавалась лучше в {comparison['second_wins']} месяцах.",
        f"Равенство: {comparison['ties']} месяцев.",
        "",
    ])
    lines.extend(numpy_report(records, comparison))
    return lines, comparison


def main():
    RESULTS_DIR.mkdir(exist_ok=True)
    CHARTS_DIR.mkdir(exist_ok=True)

    records = read_sales(DATA_FILE)
    answers, comparison = build_answers(records)

    answers_file = RESULTS_DIR / "answers.txt"
    answers_file.write_text("\n".join(answers) + "\n", encoding="utf-8")

    plot_yearly_sales(records)
    plot_console_totals(records)
    plot_sales_histogram(records)
    plot_console_scatter(comparison)
    plot_seasonality(records)
    plot_period_comparison(compare_periods(records))
    plot_generation_totals(records)
    plot_portable_vs_home(portable_vs_home(records))
    plot_observation_periods(records)

    print("\n".join(answers))
    print(f"\nОтветы сохранены: {answers_file}")
    print(f"Графики сохранены: {CHARTS_DIR}")


if __name__ == "__main__":
    main()
