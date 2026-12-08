from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "students.csv"
OUTPUT_DIR = BASE_DIR / "output"

SUBJECTS = ["python", "sql", "html", "mathematics"]


# Завантаження даних із CSV-файлу

def load_data() -> pd.DataFrame:

    df = pd.read_csv(
        DATA_FILE,
        sep="\t",
        encoding="utf-8-sig"
    )

    return df


# Первинне дослідження даних

def explore_data(df: pd.DataFrame) -> None:

    print("\n2. ЗАВАНТАЖЕННЯ ТА ДОСЛІДЖЕННЯ ДАНИХ")
    print("=" * 70)

    print("\nПерші 5 записів:")
    print(df.head(5).to_string(index=False))

    print("\nОстанні 5 записів:")
    print(df.tail(5).to_string(index=False))

    print("\nРозмір DataFrame:", df.shape)
    print("Кількість рядків:", df.shape[0])
    print("Кількість стовпців:", df.shape[1])

    print("\nІнформація про типи даних:")
    df.info()

    print("\nПропущені значення:")
    print(df.isna().sum())

    print("\nЗагальна кількість пропущених значень:")
    print(df.isna().sum().sum())

    print("\nКількість студентів у кожній групі:")
    print(df["group"].value_counts().sort_index())

    print("\nКількість унікальних значень віку:")
    print(df["age"].nunique())