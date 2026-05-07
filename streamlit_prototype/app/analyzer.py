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
    # ursache für unerfüllbarkeit finden
    groups = find_groups(persons)
    if (len(groups) * capacity) < len(persons):
        pass
    return message
