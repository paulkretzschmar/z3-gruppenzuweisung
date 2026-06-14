import streamlit as st
from pathlib import Path
from streamlit_prototype.app.utils.constants import (
    PREFERRED_KEYWORDS,
    EXCLUDED_KEYWORDS,
)

IMAGE_DIR = Path(__file__).resolve().parent.parent / "assets"


def show_image(filename, caption):
    image_path = IMAGE_DIR / filename
    if image_path.exists():
        st.image(str(image_path), caption=caption)
    else:
        st.info(f"Bild fehlt noch: {filename}")


st.title("How-to-Use")
st.divider()
st.subheader("1. Moodle-Aktivität erstellen")
st.markdown(
    """
    Lege in Moodle eine Feedback-Aktivität an, mit der alle Teilnehmenden ihre Wünsche
    abgeben können.
    """
)
show_image("feedback_icon.png", "Aktivität Feedback in Moodle auswählen")
st.markdown(
    """
    Wichtig ist, dass die Abgabe nicht anonym erfolgt. Nur dann enthält der
    CSV-Export später die Spalte **Vollständiger Name**, die für die
    Zuteilung benötigt wird.
    """
)
show_image("not_anonymous.png", "Anonyme Abgaben deaktivieren")
st.divider()
st.subheader("2. Fragen für Wünsche und Ausschlüsse anlegen")
st.markdown(
    """
    Erstelle Fragen für die Gruppenwünsche und/oder Fragen für Gruppen,
    denen eine Person nicht zugeteilt werden soll.

    Dabei ist wichtig, pro Frage nur eine Antwort zu erlauben, damit die
    Ergebnisse richtig verarbeitet werden können
    """
)
show_image("single_choice.png", "Single-Choice-Frage für eine Gruppe verwenden")
st.markdown(
    """
    Die Anwendung erkennt passende CSV-Spalten über Wörter im Fragetitel:
    """
)
preferred_str = ", ".join(PREFERRED_KEYWORDS)
excluded_str = ", ".join(EXCLUDED_KEYWORDS)
st.text(f"Schlüsselwörter für Gruppenwünsche: {preferred_str}")
st.text(f"Schlüsselwörter für Ausschlüsse: {excluded_str}")
show_image("poll_example.png", "Beispiel für mehrere Wunsch- und Ausschlussfragen")
st.markdown(
    """
    Außerdem ist die Reihenfolge der Wunschfragen relevant. Der erste Wunsch zählt am
    stärksten, danach werden die Wünsche niedriger bewertet.
    """
)
st.divider()
st.subheader("3. Ergebnisse als CSV herunterladen")
st.markdown(
    """
    Wenn alle Teilnehmenden geantwortet haben, öffne in Moodle die Ergebnisse
    der Aktivität und lade sie als CSV-Datei herunter.

    Die CSV muss mindestens die Spalte **Vollständiger Name** enthalten. Die
    Wunsch- und Ausschlussfragen müssen in den Spaltentiteln eines der oben
    genannten Schlüsselwörter enthalten.
    """
)
show_image("csv_download.png", "Moodle-Ergebnisse als CSV exportieren")
st.divider()
st.subheader("4. CSV in der App hochladen")
st.markdown(
    """
    Wechsle zurück zur Seite **Gruppenzuteilung** und lade die CSV-Datei hoch.
    Trage danach die maximale **Kapazität pro Gruppe** ein und starte die
    Zuteilung.
    """
)
if st.button("Zur Gruppenzuteilung", use_container_width=True):
    st.switch_page("pages/group_assignment.py")
st.divider()
st.subheader("5. Ergebnis prüfen")
st.markdown(
    """
    Nach dem Start zeigt die Anwendung eine Tabelle mit allen Teilnehmenden, der
    zugeteilten Gruppe und einem Score.

    - Ein hoher Score bedeutet, dass die Person eine bevorzugte Gruppe bekommen hat.
    - Ein Score von `0` bedeutet, dass keine Wunschgruppe erfüllt werden konnte.
    - Gruppen, die eine Person ausgeschlossen hat, werden nicht zugeteilt.
    """
)
st.divider()
st.subheader("Häufige Probleme")
st.markdown(
    """
    **Es wurden keine Gruppen gefunden**

    Die Spaltentitel der Fragen enthalten vermutlich keine erkannten
    Schlüsselwörter wie 'Wunsch' oder 'Ausschluss'.

    **Die Kapazität reicht nicht für alle Teilnehmenden aus**

    Erhöhe die Kapazität pro Gruppe oder lege zusätzliche Gruppen in den
    Antwortmöglichkeiten an.

    **Folgende Gruppen wurden zu häufig ausgeschlossen**

    Mindestens eine Gruppe wurde von zu vielen Teilnehmenden ausgeschlossen.
    Dadurch gibt es keine gültige Lösung mit den aktuellen Antworten.
    """
)
