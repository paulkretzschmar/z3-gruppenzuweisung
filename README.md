# Präferenzbasierte Gruppenzuweisung mit Z3

## Inhaltsverzeichnis

- [Aufgabenstellung](#aufgabenstellung)
- [Zeitplan](#zeitplan)
- [User-Sories](#user-strories)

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

#### KW16 - KW18 (13.04. - 03.05.): 
- Einarbeitung in Z3
- Daten aus Moodle-Aktivitäten verarbeiten
- Priorisierung und Gewichtung der Gruppenwünsche
- Webanwendung-Prototyp

#### KW19 - KW21 (04.05. - 24.05.):
- How-to-use-Anleitung
- Analyzer bei Unerfüllbarkeit
- mathematisches Modell und Constraints formulieren

#### KW22 - KW27 (25.05. - 05.07.): 
- Schreiben
- Webanwendung finalisieren, testen und evaluieren

#### KW28 (bis 12.07.): 
- Finalisierung

## User-Strories

### Abstimmung

Als Dozent möchte ich die Anzahl der Gruppenwünsche einstellen können,
damit ich die Abstimmung an die Größe des Kurses anpassen kann.

Als Studierender möchte ich Gruppen ausschließen können,
damit ich Termine ausschließen kann, an denen ich keine Zeit habe.

### Benutzung

Als Dozent möchte ich eine CSV-Datei aus Moodle hochladen können,
damit ich die Abstimmungsergebnisse einfach in die Anwendung übernehmen kann.

Als Dozent möchte ich die Gruppenzuweisung automatisch berechnen lassen,
damit ich Zeit spare und keine manuelle Einteilung vornehmen muss.

Als Dozent möchte ich die Zuweisung als Datei herunterladen können,
damit ich sie weiterverwenden oder veröffentlichen kann.

Als Dozent möchte ich sehen, wie gut die Wünsche erfüllt wurden,
damit ich die Qualität der Lösung bewerten kann.

### bei Unerfüllbarkeit

Als Dozent möchte ich informiert werden, wenn keine gültige Zuweisung existiert,
damit ich Parameter wie die Gruppenkapazität anpassen kann.
