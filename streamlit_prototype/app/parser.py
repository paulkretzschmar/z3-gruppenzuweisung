import pandas as pd
from streamlit_prototype.app.globals import (
    NAME_COL,
    PREFERRED_KEYWORDS,
    EXCLUDED_KEYWORDS,
)

class Person:
    def __init__(self, name, preferred_with_scores, excluded):
        self.name = name
        self.preferred_with_scores = preferred_with_scores
        self.excluded = excluded

def parse_csv(file):
    df = pd.read_csv(file)
    # relevante spalten finden
    preferred_columns = []
    excluded_columns = []
    for col in df.columns:
        if any(k in col.lower() for k in PREFERRED_KEYWORDS):
            preferred_columns.append(col)
        elif any(k in col.lower() for k in EXCLUDED_KEYWORDS):
            excluded_columns.append(col)
    # personen erstellen
    persons = []
    for _, row in df.iterrows():
        name = row[NAME_COL].strip()
        preferred_with_scores = {}
        max_score = len(preferred_columns) * 2
        for index, col in enumerate(preferred_columns):
            if pd.notna(row[col]):
                group = row[col].strip()
                score = max_score - index
                preferred_with_scores[group] = score
        excluded = [row[col].strip() for col in excluded_columns if pd.notna(row[col])]
        persons.append(Person(name, preferred_with_scores, excluded))
    return persons
