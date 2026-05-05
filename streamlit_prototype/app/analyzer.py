from streamlit_prototype.app.globals import *

def analyze_scores(assignment):
    # default
    message = None
    # scores überprüfen
    max_score = assignment[SCORE_COL].max()
    if (assignment[SCORE_COL] == 0).any() and max_score != 0:
        message = "Nicht alle Personen konnten einer gewünschten Gruppe zugeteilt werden"
    return message

def analyze_unsat(persons, capacity):
    # default message
    message = "Keine gültige Zuweisung gefunden"
    # ursache für unerfüllbarkeit finden
    return message
