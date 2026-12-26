# Task Tracker API · Schnittstellentests mit Postman

**Babak Radmaneshi** · Postman Academy · API Beginner Path

Ich habe eine REST-Schnittstelle zur Aufgabenverwaltung mit einem Postman-Mock-Server simuliert. Für vier HTTP-Anfragen habe ich mit JavaScript geprüft, ob der zurückgegebene Statuscode der Vorgabe entspricht.

[Projektbericht · 1 Seite](Projektbericht.pdf) · [Lernunterlagen · 10 Seiten](API-Lernunterlagen.pdf) · [Postman API Beginner auf Credly](https://www.credly.com/badges/722517ba-6772-4bce-8797-ebc915c165c4/public_url)

## Ergebnisse aus dem Kursprojekt

| Anfrage | Testfall | Erwartet | Nach Korrektur erhalten |
| --- | --- | --- | --- |
| GET `/tasks` | Aufgaben abrufen | 200 | 200 OK |
| POST `/tasks` | Aufgabe anlegen | 201 | 201 Created |
| PUT `/tasks/1` | Aufgabe ersetzen | 200 | 200 OK |
| DELETE `/tasks/1` | Aufgabe löschen | 204 | 204 No Content |

## Wie ich zwei Fehler eingegrenzt habe

PUT und DELETE lieferten zunächst **404 Not Found**. Für den Pfadparameter `:id` fehlte der Wert. Nachdem ich die ID auf `1` gesetzt hatte, fand der Mock-Server die passenden Beispiele.

Bei DELETE zeigte der Test anschließend einen zweiten Fehler. Der Server antwortete mit **200 OK**, obwohl der Test **204 No Content** verlangte. Ich überprüfte den Statuscode der gespeicherten Beispielantwort. Beim erneuten Test lieferte der Mock 204. Der Fall zeigt, warum sich die Prüfung des exakten Statuscodes lohnt, auch wenn beide Codes einen Erfolg melden.

## Tests selbst ausprobieren

Die [Postman-Collection](Task-Tracker.postman_collection.json) wurde anhand der dokumentierten Anfragen, Beispielantworten und Tests rekonstruiert. Der [lokale Mock-Server](mock_server.py) ist eine ergänzende Demo für dieses Repository. Im ursprünglichen Kursprojekt kam der Mock-Server von Postman zum Einsatz.

1. Das Repository herunterladen und entpacken. Python 3 und die Postman-Desktop-App werden für diese Variante benötigt.
2. Im Projektordner im Terminal `python3 mock_server.py` ausführen. Die Collection und das Python-Skript müssen im selben Ordner liegen.
3. In Postman über **Import** die Datei `Task-Tracker.postman_collection.json` auswählen.
4. Die Collection ohne aktive Umgebung ausführen. Die Variable `baseURL` verweist auf `http://127.0.0.1:8765`. Für PUT und DELETE ist die ID `1` voreingestellt.
5. Die vier Testergebnisse mit der Tabelle vergleichen. Zum Beenden des Servers im Terminal **Ctrl+C** drücken.

**Fehler nachstellen** · Den Pfadparameter der PUT-Anfrage vorübergehend auf `99` setzen. Der lokale Mock liefert 404 und der Test auf 200 schlägt fehl. Mit der ID `1` besteht er wieder.

## Was die Tests abdecken

Der lokale Mock ordnet Methode und Pfad einer gespeicherten Antwort zu. Er ignoriert die gesendeten JSON-Daten. Deshalb können die Werte der Beispielantwort von der Anfrage abweichen. Die Tests prüfen ausschließlich Statuscodes. Sie belegen weder eine dauerhafte Datenänderung noch die fachliche Korrektheit der Antwortinhalte.
