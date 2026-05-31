import streamlit as st
from streamlit_prototype.app.exporter import to_excel_bytes
from streamlit_prototype.app.parser import parse_csv
from streamlit_prototype.app.solver import solve_assignment
from streamlit_prototype.app.presenter import style_score, present_metrics
from streamlit_prototype.app.analyzer import (
    analyze_scores,
    analyze_unsat,
    calc_metrics,
)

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
        try:
            # zuweisungs-logik
            persons = parse_csv(file)
            assignment = solve_assignment(persons, capacity)
            # ergebnis anzeigen
            if assignment is not None:
                message = analyze_scores(assignment)
                metrics = calc_metrics(assignment)
                st.subheader("Optimale Zuteilung")
                if message is not None:
                    st.warning(message)
                st.dataframe(style_score(assignment))
                # metriken
                st.dataframe(present_metrics(metrics), hide_index=True)
                st.divider()
                # download
                csv_data = assignment.to_csv(index=False).encode("utf-8-sig")
                excel_data = to_excel_bytes(assignment)
                download_col1, download_col2 = st.columns(2)
                download_col1.download_button(
                    "CSV herunterladen",
                    data=csv_data,
                    file_name="gruppenzuteilung.csv",
                    mime="text/csv",
                    use_container_width=True,
                )
                download_col2.download_button(
                    "Excel herunterladen",
                    data=excel_data,
                    file_name="gruppenzuteilung.xlsx",
                    mime=(
                        "application/vnd.openxmlformats-officedocument."
                        "spreadsheetml.sheet"
                    ),
                    use_container_width=True,
                )
            else:
                message = analyze_unsat(persons, capacity)
                st.warning(message)
        except ValueError as error:
            st.error(str(error))
    else:
        st.warning("keine CSV-Datei hochgeladen")
