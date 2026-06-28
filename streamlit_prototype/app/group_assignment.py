import logging
import pandas as pd
import streamlit as st
from io import BytesIO
from hashlib import sha256
from utils.parser import parse_csv
from utils.solver import solve_assignment
from utils.presenter import style_score, present_metrics
from utils.analyzer import (
    analyze_scores,
    analyze_unsat,
    calc_metrics,
)

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)


def input_signature(file, capacity):
    if file is None:
        return None
    file_hash = sha256(file.getvalue()).hexdigest()
    return file.name, file_hash, capacity


def show_assignment(assignment):
    message = analyze_scores(assignment)
    metrics = calc_metrics(assignment)
    # erfüllte erstwünsche loggen
    logger.info(f"  Erfüllte Erstwünsche: {metrics['max_score_percentage']:.1f}%\n")
    # zuteilung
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
        mime=("application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"),
        use_container_width=True,
    )


def to_excel_bytes(dataframe):
    output = BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        dataframe.to_excel(writer, index=False, sheet_name="Zuteilung")
    return output.getvalue()


st.title("Gruppenzuteilung mit Z3")
st.divider()
# inputs
file = st.file_uploader(
    "CSV-Datei hochladen", type=["csv"], accept_multiple_files=False
)
capacity = st.number_input("Kapazität pro Gruppe", min_value=1, value=10)
# input auf veränderung prüfen
current_input_signature = input_signature(file, capacity)
if current_input_signature != st.session_state.get("input_signature"):
    st.session_state["input_signature"] = current_input_signature
    st.session_state.pop("assignment", None)
col1, col2 = st.columns(2)
with col1:
    # zuweisungs-button
    assign_clicked = st.button("Zuteilung starten", use_container_width=True)
with col2:
    # how-to-use link
    if st.button("How-to-Use", use_container_width=True):
        st.switch_page("pages/how_to_use.py")
st.divider()
# outputs
if assign_clicked:
    with st.spinner("Zuteilung läuft"):
        if file is not None:
            try:
                # logger für zeit-tracking
                logger.info(f"Zeiten für {file.name}")
                # zuweisungs-logik
                persons, groups = parse_csv(file)
                assignment = solve_assignment(persons, groups, capacity)
                if assignment is not None:
                    st.session_state["assignment"] = assignment
                else:
                    st.session_state.pop("assignment", None)
                    message = analyze_unsat(persons, groups, capacity)
                    st.warning(message)
            except ValueError as error:
                st.session_state.pop("assignment", None)
                st.error(str(error))
        else:
            st.session_state.pop("assignment", None)
            st.warning("keine CSV-Datei hochgeladen")
if "assignment" in st.session_state:
    show_assignment(st.session_state["assignment"])
