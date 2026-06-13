import pandas as pd
from dataclasses import dataclass
from streamlit_prototype.app.globals import (
    NAME_COL,
    PREFERRED_KEYWORDS,
    EXCLUDED_KEYWORDS,
)


@dataclass(frozen=True)
class Person:
    name: str
    preferred_with_scores: dict
    excluded: list


def normalize_value(value):
    if pd.isna(value):
        return None
    text = " ".join(str(value).strip().split())
    return text or None


def parse_csv(file):
    df = pd.read_csv(file, dtype=str)
    if NAME_COL not in df.columns:
        raise ValueError(f"Die CSV enthält keine Spalte '{NAME_COL}'.")
    # relevante spalten finden
    preferred_columns = []
    excluded_columns = []
    for col in df.columns:
        if any(k in col.lower() for k in PREFERRED_KEYWORDS):
            preferred_columns.append(col)
        elif any(k in col.lower() for k in EXCLUDED_KEYWORDS):
            excluded_columns.append(col)
    # listen erstellen
    persons = []
    groups = set()
    # listen füllen
    for index, row in df.iterrows():
        name = normalize_value(row[NAME_COL])
        if name is None:
            raise ValueError(f"In Zeile {index + 2} fehlt der Name.")
        preferred_with_scores = {}
        num_preferences = len(preferred_columns)
        for preference_index, col in enumerate(preferred_columns):
            group = normalize_value(row[col])
            if group is not None and group not in preferred_with_scores:
                score = 2 ** (num_preferences - preference_index - 1)
                preferred_with_scores[group] = score
                groups.add(group)
        excluded = []
        for col in excluded_columns:
            group = normalize_value(row[col])
            if group is not None and group not in excluded:
                excluded.append(group)
                groups.add(group)
        persons.append(Person(name, preferred_with_scores, excluded))
    if not persons:
        raise ValueError("Die CSV enthält keine Teilnehmenden.")
    return persons, sorted(list(groups))
