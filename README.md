# Präferenzbasierte Gruppenzuweisung mit Z3

## Inhaltsverzeichnis

- [Aufgabenstellung](#aufgabenstellung)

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
