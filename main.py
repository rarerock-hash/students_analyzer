import pandas as pd

from data_loader import (
    load_data,
    explore_data
)

from data_processor import (
    process_data,
    split_groups
)

from data_analyzer import (
    filter_students,
    compare_groups,
    analyze_subjects,
    generate_report
)


# Налаштування відображення таблиць

pd.set_option("display.max_columns", None)
pd.set_option("display.max_rows", None)
pd.set_option("display.width", 200)
pd.set_option("display.precision", 2)


# Головна функція програми

def main() -> None:

    print("=" * 70)
    print("STUDENTS ANALYZER")
    print("АНАЛІЗ УСПІШНОСТІ СТУДЕНТІВ")
    print("=" * 70)

    # Завантаження даних

    df = load_data()

    # Первинне дослідження

    explore_data(df)

    # Обробка даних

    df = process_data(df)

    # Створення окремих DataFrame для груп

    split_groups(df)

    # Фільтрація та сортування

    filter_students(df)

    # Порівняння навчальних груп

    compare_groups(df)

    # Статистичний аналіз дисциплін

    analyze_subjects(df)

    # Формування підсумкового CSV-звіту

    generate_report(df)

    print("\n" + "=" * 70)
    print("УСІ ЗАВДАННЯ УСПІШНО ВИКОНАНО!")
    print("=" * 70)


if __name__ == "__main__":
    main()