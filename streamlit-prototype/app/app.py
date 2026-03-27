import streamlit as st
from parser import *

st.title("Gruppenzuweisung")

file = st.file_uploader("CSV-Datei hochladen", type=["csv"], accept_multiple_files=False)
capacity = st.number_input("Kapazität pro Gruppe", min_value=1, value=4)

if st.button("Zuweisung starten"):
    if file is not None:
        persons = parse_csv(file)
        st.subheader("Eingelesene Personen")
        for p in persons:
            st.write(f"{p.name} => Erstwunsch: {p.first_choice}, Zweitwunsch: {p.second_choice}")
    else:
        st.warning("Keine CSV-Datei hochgeladen")