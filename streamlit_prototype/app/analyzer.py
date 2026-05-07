from streamlit_prototype.app.solver import find_groups
from streamlit_prototype.app.globals import *

def analyze_scores(assignment):
    # default
    message = None
    # scores überprüfen
    max_score = assignment[SCORE_COL].max()
    if (assignment[SCORE_COL] == 0).any() and max_score != 0:
        message = "not all participants could be assigned to a preferred group"
    return message

def analyze_unsat(persons, capacity):
    # default message
    message = "no valid assignment found"
    # daten sammeln
    groups = find_groups(persons)
    groups_length = len(groups)
    persons_length = len(persons)
    max_capacity = groups_length * capacity
    free_places = max_capacity - persons_length
    max_exclusions_per_person = 0
    exclusions_per_group = {}
    for p in persons:
        max_exclusions_per_person = max(max_exclusions_per_person, len(p.excluded))
        for group in p.excluded:
            exclusions_per_group[group] = exclusions_per_group.get(group, 0) + 1
    groups_with_too_many_exclusions = [
        group for group, excluded_count in exclusions_per_group.items()
        if true #TODO
    ]
    # ursache für unerfüllbarkeit finden
    if free_places < 0:
        pass
    elif groups_length <= max_exclusions_per_person:
        pass
    elif groups_with_too_many_exclusions:
        pass
    return message
