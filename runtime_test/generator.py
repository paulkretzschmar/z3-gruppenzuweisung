import os
import csv
import random
import math

random.seed(15)

OUTPUT_DIR = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "runtime_test",
    "csv_resources",
    "runtime",
)

HEADER = [
    "Vollständiger Name",
    "Gruppen",
    "E-Mail-Adresse",
    "Datum",
    "Erstwunsch:",
    "Zweitwunsch:",
    "Diesen Termin ausschließen:",
]

NUM_STUDENTS_LIST = [50, 100, 150, 200]
PERCENTAGES = [20, 40, 60, 80, 100]
GROUP_CAPACITY = 10
DATE = "Montag, 27. April 2026, 10:40"


def create_student_data(index, total_students):
    width = 3 if total_students >= 100 else 2
    return (
        f"Student {index:0{width}d}",
        f"s{index:0{width}d}@uni.de",
    )


def create_preferences(student_group, second_group, exclude_group):
    return [
        f"Gruppe {student_group + 1}",
        f"Gruppe {second_group + 1}",
        f"Gruppe {exclude_group + 1}",
    ]


def generate_csv(num_students, percentage):
    num_groups = math.ceil(num_students / GROUP_CAPACITY)
    fulfilled_students = int(num_students * percentage / 100)
    unfulfilled_students = num_students - fulfilled_students
    # Number of groups that can satisfy first wishes
    fulfilled_groups = max(1, math.ceil(fulfilled_students / GROUP_CAPACITY))
    good_group_indices = list(range(fulfilled_groups))
    remaining_group_indices = list(range(fulfilled_groups, num_groups))
    rows = []
    student_idx = 1

    def add_student(first_group_idx, second_group_idx):
        nonlocal student_idx
        name, email = create_student_data(student_idx, num_students)
        exclude_options = [
            g
            for g in range(num_groups)
            if g != first_group_idx and g != second_group_idx
        ]
        exclude_idx = exclude_options[student_idx % len(exclude_options)]
        first, second, exclude = create_preferences(
            first_group_idx, second_group_idx, exclude_idx
        )
        rows.append([name, "", email, DATE, first, second, exclude])
        student_idx += 1

    # Students who should receive first choice
    for i in range(fulfilled_students):
        first_group_idx = good_group_indices[i % len(good_group_indices)]
        other_groups = [g for g in range(num_groups) if g != first_group_idx]
        second_group_idx = other_groups[i % len(other_groups)]
        add_student(first_group_idx, second_group_idx)
    # Students competing for already full groups
    for i in range(unfulfilled_students):
        first_group_idx = good_group_indices[i % len(good_group_indices)]
        if remaining_group_indices:
            second_group_idx = remaining_group_indices[i % len(remaining_group_indices)]
        else:
            second_group_idx = (first_group_idx + 1) % num_groups
        add_student(first_group_idx, second_group_idx)
    # Make CSV order less artificial
    random.shuffle(rows)
    # Validation
    assert len(rows) == num_students
    for row in rows:
        assert len(row) == len(HEADER)
        assert row[4].startswith("Gruppe")
        assert row[5].startswith("Gruppe")
        assert row[6].startswith("Gruppe")
    return rows


def generate_all():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for num_students in NUM_STUDENTS_LIST:
        for percentage in PERCENTAGES:
            filename = f"{num_students}p_{percentage}percent.csv"
            filepath = os.path.join(OUTPUT_DIR, filename)
            rows = generate_csv(num_students, percentage)
            with open(filepath, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f, quoting=csv.QUOTE_ALL)
                writer.writerow(HEADER)
                writer.writerows(rows)
            print(
                f"Generated {filepath} with {len(rows)} students (target: {percentage}%)"
            )
    print("\nAll files generated successfully!")


if __name__ == "__main__":
    generate_all()
