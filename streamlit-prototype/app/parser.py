import pandas as pd

class Person:
    def __init__(self, name, preferred, excluded):
        self.name = name
        self.preferred = preferred
        self.excluded = excluded

def parse_csv(file):
    df = pd.read_csv(file)
    # filter relevant columns
    preferred_columns = []
    excluded_columns = []
    for col in df.columns:
        if "wunsch" in col.lower():
            preferred_columns.append(col)
        elif "ausschluss" in col.lower():
            excluded_columns.append(col)
    # debug
    print("all_columns:", df.columns)
    print("preferred_columns:", preferred_columns)
    print("excluded_columns:", excluded_columns)
    # get choices for each person
    persons = []
    for _, row in df.iterrows():
        name = row["Vollständiger Name"]
        preferred = [row[col] for col in preferred_columns if pd.notna(row[col])]
        excluded = [row[col] for col in excluded_columns if pd.notna(row[col])]
        persons.append(Person(name, preferred, excluded))
    return persons
