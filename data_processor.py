import pandas as pd

from data_loader import SUBJECTS


# Обробка даних студентів

def process_data(df: pd.DataFrame) -> pd.DataFrame:

    print("\n3. ОБРОБКА ДАНИХ")
    print("=" * 70)

    df = df.copy()

    # Перевірка наявності дублікатів

    duplicates_count = df.duplicated().sum()

    print("\nКількість дублікатів:", duplicates_count)

    # Розрахунок середнього бала з усіх дисциплін

    df["average_score"] = df[SUBJECTS].mean(axis=1)

    # Визначення рівня успішності

    df["performance"] = pd.cut(
        df["average_score"],
        bins=[0, 60, 75, 90, float("inf")],
        labels=[
            "Poor",
            "Satisfactory",
            "Good",
            "Excellent"
        ],
        right=False
    )

    print("\nОброблені дані студентів:")
    print(df.to_string(index=False))

    print("\nРозподіл студентів за рівнем успішності:")
    print(df["performance"].value_counts())

    return df


# Створення окремого DataFrame для кожної групи

def split_groups(
    df: pd.DataFrame
) -> dict[str, pd.DataFrame]:

    groups = {
        str(group_name): group_data.copy()
        for group_name, group_data in df.groupby("group")
    }

    print("\nОКРЕМІ DATAFRAME НАВЧАЛЬНИХ ГРУП")
    print("=" * 70)

    for group_name, group_data in groups.items():

        print(f"\nГрупа {group_name}:")
        print(group_data.to_string(index=False))

    return groups