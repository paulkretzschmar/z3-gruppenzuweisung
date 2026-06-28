from pathlib import Path
from utils.parser import parse_csv
from utils.solver import solve_assignment
from utils.analyzer import calc_metrics, analyze_unsat


def run_assignment(csv_path, capacity):
    try:
        print("--- Gruppenzuteilung gestartet ---")
        print(f"Input: {csv_path}")
        print(f"Kapazität pro Gruppe: {capacity}")
        persons, groups = parse_csv(csv_path)
        print("Berechne optimale Lösung mit Z3...")
        assignment = solve_assignment(persons, groups, capacity)
        if assignment is not None:
            metrics = calc_metrics(assignment)
            print("\nZuteilung erfolgreich!")
            print(f"Teilnehmende gesamt: {metrics['participants']}")
            print(f"Durchschnittlicher Score: {metrics['average_score']:.2f}")
            print(f"Teilnehmende ohne Wunschgruppe: {metrics['zero_scores']}\n")
            print(assignment)
        else:
            message = analyze_unsat(persons, groups, capacity)
            print(f"\n{message}")
    except Exception as e:
        print(f"\nEin Fehler ist aufgetreten: {e}")


if __name__ == "__main__":
    BASE_DIR = Path(__file__).resolve().parent
    FILE = (
        BASE_DIR.parent.parent
        / "csv-resources"
        / "functionality"
        / "1_green_scores.csv"
    )
    CAPACITY = 12
    run_assignment(str(FILE), CAPACITY)
