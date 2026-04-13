# Präferenzbasierte Gruppenzuweisung mit Z3

## Inhaltsverzeichnis

- [Aufgabenstellung](#aufgabenstellung)
- [Zeitplan](#zeitplan)

## Aufgabenstellung

Im Rahmen dieser Arbeit soll das Problem der Zuweisung von Studierenden zu
Übungsgruppen mit Hilfe eines SMT-Solvers gelöst werden. Die Studierenden geben
Gruppenwünsche an, während jede Gruppe nur eine begrenzte Anzahl an Plätzen
besitzt. Die Angabe der Gruppenwünsche erfolgt dabei über Moodle-Aktivitäten.

Das Problem soll formal modelliert und dann mithilfe des Z3-Solvers automatisiert
gelöst werden.

Es soll eine Anwendung entwickelt werden, die aus Moodle-Aktivitäten exportierte
Dateien verarbeitet, eine Gruppenzuweisung mit Hilfe von Z3 ermittelt und ausgibt.
Abschließend wird die entwickelte Implementierung anhand geeigneter Testdaten
evaluiert.

## Zeitplan

KW16 - KW18 (13.04. - 03.05.): 
- Einarbeitung in Z3
- Daten aus Moodle-Aktivitäten verarbeiten
- Priorisierung der Gruppenwünsche

KW19 - KW21 (04.05. - 24.05.):
- Webanwendung-Prototyp
- mathematisches Modell und Constraints formulieren

KW22 - KW27 (25.05. - 05.07.): 
- Schreiben
- Webanwendung finalisieren, testen und evaluieren

KW28 (bis 12.07.): 
- Finalisierung