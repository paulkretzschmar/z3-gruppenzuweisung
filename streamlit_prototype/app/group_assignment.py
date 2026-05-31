import streamlit as st
from streamlit_prototype.app.parser import parse_csv
from streamlit_prototype.app.solver import solve_assignment
from streamlit_prototype.app.styling import style_score
from streamlit_prototype.app.analyzer import analyze_scores, analyze_unsat

st.title("Gruppenzuteilung")
st.divider()
# inputs
file = st.file_uploader("CSV-Datei hochladen", type=["csv"], accept_multiple_files=False)
capacity = st.number_input("Kapazität pro Gruppe", min_value=1, value=12)
col1, col2 = st.columns(2)
with col1:
    # zuweisungs-button
    assign_clicked = st.button("Zuteilung starten", use_container_width=True)
with col2:
    # how-to-use link
    if st.button("How-to-Use anzeigen", use_container_width=True):
        st.switch_page("pages/how_to_use.py")
st.divider()
# outputs
if assign_clicked:
    if file is not None:
        # zuweisungs-logik
        persons = parse_csv(file)
        assignment = solve_assignment(persons, capacity)
        # ergebnis anzeigen
        if assignment is not None:
            message = analyze_scores(assignment)
            st.subheader("Optimale Zuteilung")
            if message is not None:
                st.warning(message)
            st.dataframe(style_score(assignment))
        else:
            message = analyze_unsat(persons, capacity)
            st.warning(message)
    else:
        st.warning("keine CSV-Datei hochgeladen")
