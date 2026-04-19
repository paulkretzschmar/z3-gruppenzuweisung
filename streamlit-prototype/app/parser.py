import pandas as pd
from globals import NAME_COLUMN, PREFERRED_TAG, EXCLUDED_TAG, SCORE_OFFSET

class Person:
    def __init__(self, name, preferred_with_scores, excluded):
        self.name = name
        self.preferred_with_scores = preferred_with_scores
        self.excluded = excluded

def parse_csv(file):
    df = pd.read_csv(file)
    # filter relevant columns
    preferred_columns = []
    excluded_columns = []
    for col in df.columns:
        if PREFERRED_TAG in col.lower():
            preferred_columns.append(col)
        elif EXCLUDED_TAG in col.lower():
            excluded_columns.append(col)
    # get choices for each person
    persons = []
    for _, row in df.iterrows():
        name = row[NAME_COLUMN]
        preferred_with_scores = {}
        max_score = len(preferred_columns) + SCORE_OFFSET
        for index, col in enumerate(preferred_columns):
            if pd.notna(row[col]):
                group = row[col]
                score = max_score - index
                preferred_with_scores[group] = score
        excluded = [row[col] for col in excluded_columns if pd.notna(row[col])]
        persons.append(Person(name, preferred_with_scores, excluded))
    return persons
