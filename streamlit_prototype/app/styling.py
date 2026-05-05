def style_score(assignment):
    max_score = assignment["Score"].max()

    def color_score(value):
        if value >= max_score:
            return "background-color: #84d39b; color: #083c22;"
        elif value <= 0:
            return "background-color: #f4a6ae; color: #5f0f19;"
        else:
            return "background-color: #ffd86b; color: #5c4200;"

    return assignment.style.map(color_score, subset=["Score"])
