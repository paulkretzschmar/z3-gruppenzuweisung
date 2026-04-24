import streamlit as st
from streamlit_prototype.app.parser import *
from streamlit_prototype.app.solver import *
from streamlit_prototype.app.styling import *

st.title("Gruppenzuweisung")
# inputs
file = st.file_uploader("CSV-Datei hochladen", type=["csv"], accept_multiple_files=False)
capacity = st.number_input("Kapazität pro Gruppe", min_value=1, value=4)
# zuweisungs-logik
if st.button("Zuweisung starten"):
    if file is not None:
        # parsen
        persons = parse_csv(file)
        # solven
        groups = find_groups(persons)
        assignment = solve_groups(persons, groups, capacity)
        # ergebnis anzeigen
        if assignment is not None:
            st.divider()
            st.subheader("Optimale Zuweisung:")
            st.dataframe(style_score(assignment))
        else:
            st.warning("Keine gültige Zuweisung gefunden")
    else:
        st.warning("Keine CSV-Datei hochgeladen")
