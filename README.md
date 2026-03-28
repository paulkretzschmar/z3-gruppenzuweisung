# Zuweisung von Studierenden zu Übungsgruppen mithilfe des Z3-Solvers

## Inhaltsverzeichnis

- [Aufgabenstellung](#aufgabenstellung)
- [Zeitplan](#zeitplan)

## Aufgabenstellung

Im Rahmen dieser Arbeit soll das Problem der Zuweisung von Studierenden zu
Übungsgruppen formal modelliert werden. Die Studierenden geben dabei
Gruppenwünsche an, während jede Gruppe nur eine begrenzte Anzahl an Plätzen
besitzt. Das Problem wird in das SMT-LIB2-Format überführt und mithilfe des Z3-Solvers
automatisiert gelöst. Zudem soll eine Webanwendung entwickelt werden, die
Eingabedaten in Form von .txt-Dateien aus Moodle-Abstimmungen verarbeitet und die
berechnete Gruppenzuweisung ausgibt.

(Durch eine Modellierung als Optimierungsproblem ist es auch möglich, die
Gruppenwünsche zu priorisieren. Allerdings habe ich noch nicht herausgefunden, ob
und wie man Prioritäten in die Moodle-Abstimmung integrieren kann)

## Zeitplan

Woche 1-4: 
- Einarbeitung
- mathematisches Modell formulieren
- .txt-Datei zu SMT-LIB2

Woche 5: 
- Z3-Solver ausführen
- optional: Priorisierung einbauen

Woche 6-7: 
- Webanwendung-Prototyp

Woche 8-11: 
- Schreiben
- Webanwendung finalisieren, testen und evaluieren

Woche 12: 
- Finalisierung