from .config import settings


def analyze_scores(assignment):
    # default
    message = None
    # scores überprüfen
    max_score = assignment[settings.SCORE_COL].max()
    zero_scores = (assignment[settings.SCORE_COL] == 0).sum()
    if zero_scores > 0 and max_score != 0:
        message = f"{zero_scores} Teilnehmende konnten keiner bevorzugten Gruppe zugewiesen werden"
    return message


def calc_metrics(assignment):
    zero_scores = (assignment[settings.SCORE_COL] == 0).sum()
    max_score = assignment[settings.SCORE_COL].max()
    max_scores = (assignment[settings.SCORE_COL] == max_score).sum()
    max_score_percentage = (max_scores / len(assignment)) * 100
    return {
        "participants": len(assignment),
        "groups": len(assignment[settings.GROUP_COL].value_counts()),
        "zero_scores": zero_scores,
        "max_score_percentage": max_score_percentage,
        "average_score": assignment[settings.SCORE_COL].mean(),
    }


def analyze_unsat(persons, groups, capacity):
    # default message
    message = "Keine gültige Zuteilung gefunden"
    # daten sammeln
    groups_length = len(groups)
    max_capacity = groups_length * capacity
    exclusions_per_group = {}
    for p in persons:
        for group in p.excluded:
            exclusions_per_group[group] = exclusions_per_group.get(group, 0) + 1
    groups_with_too_many_exclusions = [
        group
        for group, excluded_count in exclusions_per_group.items()
        if (max_capacity - capacity) < excluded_count
    ]
    # ursache für unerfüllbarkeit finden
    if groups_length <= 0:
        message = "Es wurden keine Gruppen gefunden. Überprüfen Sie die CSV-Datei"
    elif max_capacity < len(persons):
        message = (
            "Die Kapazität reicht nicht für alle Teilnehmenden aus:\n\n"
            f"- {len(persons)} Teilnehmende\n"
            f"- {groups_length} Gruppen (insgesamt {max_capacity} Plätze)\n"
        )
    elif groups_with_too_many_exclusions:
        group_list = "\n".join(
            f"- {group}" for group in groups_with_too_many_exclusions
        )
        message = f"Folgende Gruppen wurden von zu vielen Teilnehmenden ausgeschlossen:\n{group_list}"
    return message
