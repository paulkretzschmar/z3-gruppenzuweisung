#!/usr/bin/env python3
"""
Generator for runtime test CSV files.

The percentage in the filename (e.g. 20percent) means:
- Exactly X% of students will receive their first wish when solved with z3.
- Each group has capacity 10, number of groups = num_students / 10.

Design:
- For X% fulfillment, allocate floor(N * X / 100) = n_fulfilled students to get their first wish.
- This consumes n_fulfilled / 10 groups fully (each group has capacity 10).
- The remaining (N - n_fulfilled) students get first wishes pointing to those already-full groups,
  so the solver CANNOT give them their first wish (capacity already exhausted).
"""

import os
import csv

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "csv-resources", "runtime")
HEADER = ["Vollständiger Name", "Gruppen", "E-Mail-Adresse", "Datum", "Erstwunsch:", "Zweitwunsch:", "Diesen Termin ausschließen:"]

NUM_STUDENTS_LIST = [50, 100, 150, 200]
PERCENTAGES = [20, 40, 60, 80, 100]


def generate_csv(num_students, percentage):
    """Generate a CSV file for runtime testing.

    The generated file ensures that solving with z3 yields exactly `percentage`%
    first-wish fulfillment, given capacity = 10 per group.

    Args:
        num_students: Total number of students (50, 100, 150, 200).
        percentage: Desired first-wish fulfillment percentage (20, 40, 60, 80, 100).
    """
    students_per_group = 10
    num_groups = num_students // students_per_group

    # Number of students whose first wish can actually be fulfilled
    n_fulfilled = int(num_students * percentage / 100)
    n_unfulfilled = num_students - n_fulfilled

    # Number of groups fully consumed by fulfilled students' first wishes
    groups_for_fulfilled = n_fulfilled // students_per_group  # always clean division

    # The "good" groups (indices 0..groups_for_fulfilled-1) are fully booked by first-wish students
    good_group_indices = list(range(groups_for_fulfilled))
    # The remaining groups (for overflow / unfulfilled students)
    remaining_group_indices = list(range(groups_for_fulfilled, num_groups))

    rows = []
    student_idx = 1

    # Generate fulfilled students (each gets their first wish in a good group)
    for i in range(n_fulfilled):
        name = f"Student {student_idx:03d}" if num_students >= 100 else f"Student {student_idx:02d}"
        email = f"s{student_idx:03d}@uni.de" if num_students >= 100 else f"s{student_idx:02d}@uni.de"

        # assign round-robin to good groups
        first_group_idx = good_group_indices[i % len(good_group_indices)]
        first_wish = f"Gruppe {first_group_idx + 1}"

        # second wish: a different group (pick from remaining good groups first, then all others)
        other_groups = [g for g in range(num_groups) if g != first_group_idx]
        second_group_idx = other_groups[i % len(other_groups)]
        second_wish = f"Gruppe {second_group_idx + 1}"

        # exclusion: yet another group
        exclude_options = [g for g in range(num_groups) if g != first_group_idx and g != second_group_idx]
        exclude_idx = exclude_options[i % len(exclude_options)]
        exclusion = f"Gruppe {exclude_idx + 1}"

        rows.append([name, "", email, "Montag, 27. April 2026, 10:40", first_wish, second_wish, exclusion])
        student_idx += 1

    # Generate unfulfilled students (their first wishes point to already-full good groups)
    for i in range(n_unfulfilled):
        name = f"Student {student_idx:03d}" if num_students >= 100 else f"Student {student_idx:02d}"
        email = f"s{student_idx:03d}@uni.de" if num_students >= 100 else f"s{student_idx:02d}@uni.de"

        # first wish: a group from the already-full good groups → cannot be fulfilled
        first_group_idx = good_group_indices[i % len(good_group_indices)]
        first_wish = f"Gruppe {first_group_idx + 1}"

        # second wish: pick from remaining groups (they'll actually end up here)
        second_group_idx = remaining_group_indices[i % len(remaining_group_indices)] if remaining_group_indices else (num_groups - 1)
        second_wish = f"Gruppe {second_group_idx + 1}"

        # exclusion: pick from remaining excluding first and second
        exclude_options = [g for g in range(num_groups) if g != first_group_idx and g != second_group_idx]
        exclude_idx = exclude_options[i % len(exclude_options)]
        exclusion = f"Gruppe {exclude_idx + 1}"

        rows.append([name, "", email, "Montag, 27. April 2026, 10:40", first_wish, second_wish, exclusion])
        student_idx += 1

    return rows


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    for num_students in NUM_STUDENTS_LIST:
        for percentage in PERCENTAGES:
            filename = f"{num_students}p_{percentage}percent.csv"
            filepath = os.path.join(OUTPUT_DIR, filename)

            rows = generate_csv(num_students, percentage)

            with open(filepath, "w", newline="") as f:
                writer = csv.writer(f, quoting=csv.QUOTE_ALL)
                writer.writerow(HEADER)
                writer.writerows(rows)

            print(f"Generated {filepath} with {len(rows)} students (target: {percentage}%)")

    print("\nAll files generated successfully!")


if __name__ == "__main__":
    main()
