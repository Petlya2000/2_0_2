import argparse
import csv
from collections import defaultdict
from tabulate import tabulate


def parse_arguments():
    """Парсинг аргументов командной строки."""
    parser = argparse.ArgumentParser(description="Process student performance data.")
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Paths to CSV files with student performance data.",
    )
    parser.add_argument(
        "--report",
        required=True,
        help="Name of the report to generate.",
    )
    return parser.parse_args()


def read_csv_files(file_paths):
    """Чтение данных из нескольких CSV-файлов."""
    data = []
    for file_path in file_paths:
        try:
            with open(file_path, mode="r", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                data.extend(list(reader))
        except FileNotFoundError:
            print(f"Error: File '{file_path}' not found.")
            exit(1)
        except Exception as e:
            print(f"Error reading file '{file_path}': {e}")
            exit(1)
    return data


def calculate_student_performance(data):
    """Расчёт средней оценки для каждого студента."""
    student_grades = defaultdict(list)

    for row in data:
        try:
            student_name = row["student_name"]
            grade = float(row["grade"])
            student_grades[student_name].append(grade)
        except KeyError:
            print("Error: Missing required columns in the data.")
            exit(1)
        except ValueError:
            print("Error: Invalid grade value in the data.")
            exit(1)

    # Рассчитываем среднюю оценку для каждого студента
    student_performance = [
        {"student_name": name, "grade": round(sum(grades) / len(grades), 2)}
        for name, grades in student_grades.items()
    ]

    # Сортируем студентов по средней оценке (по убыванию)
    student_performance.sort(key=lambda x: x["grade"], reverse=True)
    return student_performance


def generate_report(report_name, student_performance):
    """Генерация отчёта."""
    if report_name == "students-performance":
        # Вывод отчёта в консоль с вещественными числами
        print(tabulate(student_performance, headers="keys", tablefmt="grid", showindex=True, floatfmt=".2f"))

        # Сохранение отчёта в файл
        with open("students_performance_report.csv", mode="w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["student_name", "grade"])
            writer.writeheader()
            writer.writerows(student_performance)
        print("\nОтчёт сохранён в файл 'students_performance_report.csv'.")
    else:
        print(f"Error: Unknown report '{report_name}'.")
        exit(1)


def main():
    """Основная функция."""
    args = parse_arguments()
    data = read_csv_files(args.files)
    student_performance = calculate_student_performance(data)
    generate_report(args.report, student_performance)


if __name__ == "__main__":
    main()
