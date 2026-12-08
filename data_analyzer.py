import pandas as pd

from data_loader import SUBJECTS, OUTPUT_DIR


# Виведення результатів фільтрації

def print_students(
    title: str,
    students: pd.DataFrame
) -> None:

    print(f"\n{title}")
    print("Кількість студентів:", len(students))

    if students.empty:
        print("Студентів не знайдено.")
    else:
        print(students.to_string(index=False))


# Фільтрація та сортування студентів

def filter_students(df: pd.DataFrame) -> None:

    print("\n4. ФІЛЬТРАЦІЯ ТА СОРТУВАННЯ")
    print("=" * 70)

    # Студенти із середнім балом вище 85

    high_score = df.loc[
        df["average_score"] > 85
    ]

    print_students(
        "Студенти із середнім балом вище 85:",
        high_score
    )

    # Студенти з оцінкою нижче 60
    # хоча б з однієї дисципліни

    low_score = df.loc[
        (df[SUBJECTS] < 60).any(axis=1)
    ]

    print_students(
        "Студенти з оцінкою нижче 60:",
        low_score
    )

    # Студенти з відвідуваністю нижче 80%

    low_attendance = df.loc[
        df["attendance"] < 80
    ]

    print_students(
        "Студенти з відвідуваністю нижче 80%:",
        low_attendance
    )

    # Сортування за середнім балом

    sorted_students = df.sort_values(
        by="average_score",
        ascending=False,
        kind="stable"
    )

    print_students(
        "Студенти, відсортовані за середнім балом:",
        sorted_students
    )

    # Три найкращі студенти

    top_students = sorted_students.head(3)

    print_students(
        "Три найкращі студенти:",
        top_students
    )

    # Студенти віком від 18 до 20 років
    # із середнім балом вище 80

    selected_students = df.loc[
        df["age"].between(18, 20)
        & (df["average_score"] > 80)
    ]

    print_students(
        "Студенти віком 18–20 років із балом вище 80:",
        selected_students
    )


# Порівняння результатів навчальних груп

def compare_groups(df: pd.DataFrame) -> pd.DataFrame:

    print("\nПОРІВНЯННЯ НАВЧАЛЬНИХ ГРУП")
    print("=" * 70)

    group_statistics = df.groupby("group").agg(
        students_count=("id", "count"),
        average_score=("average_score", "mean"),
        average_attendance=("attendance", "mean")
    )

    group_statistics = group_statistics.sort_values(
        by="average_score",
        ascending=False
    )

    print(group_statistics.round(2))

    print("\nСередні оцінки груп за дисциплінами:")

    print(
        df.groupby("group")[SUBJECTS]
        .mean()
        .round(2)
    )

    print("\nНайуспішніша група:")
    print(group_statistics.index[0])

    return group_statistics


# Статистичний аналіз дисциплін

def analyze_subjects(
    df: pd.DataFrame
) -> pd.DataFrame:

    print("\n5. СТАТИСТИЧНИЙ АНАЛІЗ")
    print("=" * 70)

    scores = df[SUBJECTS]

    statistics = pd.DataFrame({
        "mean": scores.mean(),
        "median": scores.median(),
        "mode": [
            ", ".join(
                str(value)
                for value in scores[subject].mode()
            )
            for subject in SUBJECTS
        ],
        "min": scores.min(),
        "max": scores.max(),
        "std": scores.std(),
        "variance": scores.var(),
        "q1": scores.quantile(0.25),
        "q3": scores.quantile(0.75)
    })

    statistics.index.name = "subject"

    print("\nСтатистика за всіма дисциплінами:")
    print(statistics.round(2).to_string())

    return statistics


# Формування підсумкового звіту

def generate_report(
    df: pd.DataFrame
) -> pd.DataFrame:

    print("\n6. ФОРМУВАННЯ ЗВІТУ")
    print("=" * 70)

    subject_means = df[SUBJECTS].mean()

    best_student = df.loc[
        df["average_score"].idxmax()
    ]

    report = pd.DataFrame([{
        "total_students": len(df),
        "total_groups": df["group"].nunique(),
        "overall_average_score": round(
            df["average_score"].mean(), 2
        ),
        "best_subject": subject_means.idxmax(),
        "hardest_subject": subject_means.idxmin(),
        "best_student": best_student["name"],
        "average_attendance": round(
            df["attendance"].mean(), 2
        )
    }])

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    output_file = OUTPUT_DIR / "students_report.csv"

    report.to_csv(
        output_file,
        index=False,
        encoding="utf-8-sig",
        float_format="%.2f"
    )

    print("\nЗагальна кількість студентів:",
          len(df))

    print("Кількість груп:",
          df["group"].nunique())

    print(f"Загальний середній бал: "
          f"{df['average_score'].mean():.2f}")

    print("Найкраща дисципліна:",
          subject_means.idxmax())

    print("Найскладніша дисципліна:",
          subject_means.idxmin())

    print("Найкращий студент:",
          best_student["name"])

    print(f"Бал найкращого студента: "
          f"{best_student['average_score']:.2f}")

    print(f"Середня відвідуваність: "
          f"{df['attendance'].mean():.2f}%")

    print("\nЗвіт збережено:", output_file.name)

    return report