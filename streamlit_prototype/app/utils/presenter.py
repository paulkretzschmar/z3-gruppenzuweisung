import pandas as pd
from streamlit_prototype.app.utils.constants import SCORE_COL


def present_metrics(metrics):
    return pd.DataFrame(
        [
            {
                "Teilnehmende": metrics["participants"],
                "Gruppen": metrics["groups"],
                "ohne Wunschgruppe": metrics["zero_scores"],
                "Score Durchschnitt": f"{metrics['average_score']:.1f}",
            }
        ]
    ).astype(str)


def style_score(assignment):
    max_score = assignment[SCORE_COL].max()

    def color_score(value):
        if value >= max_score:
            return "background-color: #84d39b; color: #083c22;"
        elif value <= 0:
            return "background-color: #f4a6ae; color: #5f0f19;"
        else:
            return "background-color: #ffd86b; color: #5c4200;"

    return assignment.style.map(color_score, subset=[SCORE_COL])
