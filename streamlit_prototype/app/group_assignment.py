import streamlit as st
from streamlit_prototype.app.parser import *
from streamlit_prototype.app.solver import *
from streamlit_prototype.app.analyzer import *
from streamlit_prototype.app.styling import *

st.title("Group-Assignment")
st.divider()
# inputs
file = st.file_uploader("upload CSV-file", type=["csv"], accept_multiple_files=False)
capacity = st.number_input("capacity per group", min_value=1, value=4)
# zuweisungs-logik
if st.button("assign groups"):
    if file is not None:
        persons = parse_csv(file)
        assignment = solve_groups(persons, capacity)
        # ergebnis anzeigen
        if assignment is not None:
            message = analyze_scores(assignment)
            st.divider()
            st.subheader("optimal assignment")
            if message is not None:
                st.warning(message)
            st.dataframe(style_score(assignment))
        else:
            message = analyze_unsat(persons, capacity)
            st.warning(message)
    else:
        st.warning("no CSV-file uploaded")
