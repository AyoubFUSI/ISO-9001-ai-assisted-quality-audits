# Evidence Before Approval

[English](WHITEPAPER.md) · [Deutsche Projektübersicht](README.de.md)

**KI-gestützte Prozessaudits mit Fertigungsnachweisen und fachlicher Prüfung**  
Mohamed Ayoub Aichouni

## 1. Ein Fertigungsbegleitschein mit leerem Prüffeld

Die fiktive Arbeitsanweisung `DEMO-SOP-041@6` verlangt, die Einrichtprüfung vor der Freigabe des ersten Teils zu dokumentieren. Im Fertigungsbegleitschein `DEMO-TRAVELER-201@1` ist die Freigabe um 08:42 Uhr eingetragen. Das Prüffeld ist leer. Aus diesen Unterlagen lässt sich folgender Entwurf ableiten.

> Im vorgelegten Fertigungsbegleitschein für Charge DEMO-BATCH-201 ist die Erstteilfreigabe um 08:42 Uhr dokumentiert. Das Feld für die Einrichtprüfung ist leer. Die Arbeitsanweisung DEMO-SOP-041 in Revision 6 verlangt, die Einrichtprüfung vor der Erstteilfreigabe zu dokumentieren.

Der Auditor kann nach einem separaten Nachweis fragen oder die Feststellung auf die belegten Tatsachen begrenzen. Ein leeres Feld lässt offen, ob die Prüfung tatsächlich durchgeführt wurde. Ein Entwurf mit der Aussage „Die Einrichtprüfung wurde übersprungen“ könnte dieselben Quellen nennen und die Verweisprüfung bestehen. Die Formulierung müsste bei der fachlichen Prüfung korrigiert werden.

## 2. Von der Prüfanforderung zur Auditfeststellung

Ein Prüfplan kann die Prüfung, ihren Zeitpunkt und den vorgesehenen Ablageort des Ergebnisses festlegen. Im Beispiel liefert die Arbeitsanweisung das Prüfkriterium. Der Fertigungsbegleitschein ist der zu prüfende Nachweis. Bei einem leeren Feld kann der Auditor nachfragen, wo das Ergebnis üblicherweise erfasst wird, und einen weiteren Nachweis prüfen. Daraus ergibt sich, ob die vorhandenen Unterlagen eine Feststellung zur Dokumentation tragen oder eine Untersuchung des Prozesses erforderlich ist.

### Nachweisverweise vorab prüfen

Die Demo gleicht Chargenkennung und Nachweisverweise im Entwurf mit den fiktiven Unterlagen ab. Ein Entwurf mit Revision 5 wird blockiert, weil für die Charge Revision 6 gilt. Bei passenden Verweisen endet der Ablauf bei `AWAITING_REVIEW`.

```mermaid
flowchart TD
    C["Arbeitsanweisung Rev. 6"] --> D["Entwurf mit zwei Nachweisverweisen"]
    T["Fertigungsbegleitschein Rev. 1"] --> D
    D --> A["Auditor liest die Nachweise"]
    A --> Q{"Tragen die Nachweise die Formulierung?"}
    Q -->|Ja| F["Feststellung dokumentieren"]
    Q -->|Unklar| E["Weitere Nachweise anfordern"]
```

## 3. Verifikation und Grenzen

Das Prüfkriterium lautet **kein eingereichter Entwurf zur fachlichen Prüfung bei acht ungültigen Varianten**. Die Varianten umfassen eine veraltete Revision, einen erfundenen Nachweis, einen Fremdchargennachweis, einen fehlenden Pflichtnachweis, eine falsche Chargenkennung, eine im Entwurf enthaltene Entscheidung, einen fehlerhaft formatierten Verweis und doppelte Verweise. Ein gültiges Beispiel erreicht `AWAITING_REVIEW`.

Die gespeicherten Beispiele verwenden vorbereitete Entwürfe. Der optionale Kommandozeilenaufruf kann mit Claude Code, Codex oder Gemini CLI einen Entwurf aus derselben KI-Anleitung und denselben fiktiven Unterlagen erzeugen. Die automatisierten Tests verwenden simulierte Antworten der Anbieter. Die Ergebnisse belegen das Verhalten in den mitgelieferten Fällen. Modellgenauigkeit, Zeitersparnis und Nutzen im laufenden Auditbetrieb wurden nicht gemessen.

## 4. Kommerzielle Lizenzierung von TraceExcellence

Die Demo verwendet fiktive Daten und Prüfregeln zur Veranschaulichung. Die proprietären Schutzmechanismen und Validierungsprüfungen von TraceExcellence können nach Fertigstellung des Produkts unter einer kommerziellen Lizenz erworben werden. Sie sollen das Risiko unbelegter KI-Aussagen senken.
