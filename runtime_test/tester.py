import sys
import logging
import csv as csv_module
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from streamlit_prototype.app.utils.parser import parse_csv
from streamlit_prototype.app.utils.solver import solve_assignment
from streamlit_prototype.app.utils.config import settings

RUNTIME_DIR = Path(__file__).resolve().parent.parent / "csv-resources" / "runtime"
GROUP_CAPACITY = 10

# Configure logging to capture solver output
logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)


def count_csv_rows(filepath):
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv_module.reader(f)
        count = sum(1 for _ in reader)
    return count


def run_tests():
    csv_files = sorted(RUNTIME_DIR.glob("*.csv"))
    if not csv_files:
        print(f"No CSV files found in {RUNTIME_DIR}")
        return
    logger.info(f"Found {len(csv_files)} test files in {RUNTIME_DIR}")
    logger.info("=" * 50)
    for filepath in csv_files:
        filename = filepath.name
        logger.info(f"Zeiten für {filename}")
        # Parse CSV
        persons, file_groups = parse_csv(str(filepath))
        df = solve_assignment(persons, file_groups, capacity=GROUP_CAPACITY)
        if df is None:
            logger.info("  Keine Lösung gefunden!")
            continue
        # Calculate first-wish fulfillment
        max_score = df[settings.SCORE_COL].max()
        max_scores = (df[settings.SCORE_COL] == max_score).sum()
        max_score_percentage = (max_scores / len(df)) * 100
        logger.info(f"  Erfüllte Erstwünsche: {max_score_percentage:.1f}%\n")
    logger.info("=" * 50)
    logger.info("All tests completed.")


if __name__ == "__main__":
    run_tests()
