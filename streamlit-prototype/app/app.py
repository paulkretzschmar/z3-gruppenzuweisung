import streamlit as st
from parser import *
from solver import *

st.title("Gruppenzuweisung")
# inputs
file = st.file_uploader("CSV-Datei hochladen", type=["csv"], accept_multiple_files=False)
capacity = st.number_input("Kapazität pro Gruppe", min_value=1, value=4)
# zuweisungs-logik
if st.button("Zuweisung starten"):
    if file is not None:
        # parsen
        persons = parse_csv(file)
        # 
        groups = find_groups(persons)
        # solven
        assignment = solve_groups(persons, groups, capacity)
        if assignment:
            st.write("Zuweisung erfolgreich:")
            for person, group in assignment.items():
                st.write(f"{person}: {group}")
        else:
            st.write("Keine gültige Zuweisung gefunden")
    else:
        st.warning("Keine CSV-Datei hochgeladen")
