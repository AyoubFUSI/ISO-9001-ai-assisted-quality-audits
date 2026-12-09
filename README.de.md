# Evidence Before Approval

[English](README.md) · [Whitepaper auf Deutsch](WHITEPAPER.de.md)

Ein lauffähiges Beispiel für KI-gestützte Prozessaudits in der Produktionsqualität von Mohamed Ayoub Aichouni. In einem fiktiven Fertigungsbegleitschein ist die Erstteilfreigabe um 08:42 Uhr dokumentiert. Das Feld für die Einrichtprüfung ist leer. Die Arbeitsanweisung `DEMO-SOP-041@6` verlangt, die Prüfung vor der Freigabe zu dokumentieren.

```mermaid
flowchart TD
    P["Fiktive Nachweise"] --> D["Entwurf der Auditfeststellung"]
    D --> V{"Passen Charge und Nachweisverweise?"}
    V -->|Nein| B["Entwurf blockiert"]
    V -->|Ja| R["Fachliche Prüfung ausstehend"]
    R --> H{"Auditor bewertet die Nachweise"}
    H -->|Nachweise reichen nicht aus| E["Weitere Nachweise anfordern"]
    H -->|Nachweise reichen aus| F["Feststellung im Audit dokumentieren"]
```

Die Software endet bei `AWAITING_REVIEW`. Die letzten beiden Schritte zeigen die möglichen Entscheidungen im Auditprozess.

## Nutzen für die Qualitätsleitung

Der Ansatz soll den Aufwand für die Vorbereitung und Nacharbeit senken, wenn ein Qualitätsteam regelmäßig mit ähnlichen Unterlagen arbeitet. Falsche Verweise fallen bereits vor der fachlichen Prüfung auf.

| Aufgabe | Manueller Ablauf | Ablauf mit der Demo | Möglicher Nutzen |
|---|---|---|---|
| Auditfeststellung vorbereiten | Chargenunterlagen und gültige Arbeitsanweisung suchen und den ersten Entwurf schreiben. | Aus den bereitgestellten Unterlagen einen Entwurf mit eindeutigen Nachweisverweisen erstellen. | Weniger Aufwand für das Zusammenstellen und Übertragen von Informationen, sobald die Unterlagen vorliegen. |
| Charge und Dokumentenrevision prüfen | Charge und zitierte Revision bei der fachlichen Prüfung abgleichen. | Charge und Revision vor der fachlichen Prüfung mit den bereitgestellten Unterlagen abgleichen. | Falsche Verweise früher erkennen und Korrekturschleifen vermeiden. |
| Fall an eine andere Fachkraft übergeben | Erläutern, welche Unterlagen vorlagen und welche Nachweise fehlen. | Einen einheitlichen Entwurf mit eindeutigen Nachweisverweisen übergeben. Die prüfende Fachkraft hält offene Nachweise fest. | Einfachere Übergaben und eine klare Grundlage für Rückfragen. |

Die Fachkraft stellt die Unterlagen zusammen, bewertet die Aussage anhand der Nachweise und verantwortet die Auditentscheidung. Für einen Vergleich zählt der gesamte Aufwand. Messgrößen sind die Arbeitszeit je freigegebener Feststellung, die Zahl der zur Korrektur zurückgegebenen Entwürfe mit falschen Verweisen und die bei der Prüfung gefundenen unbelegten Aussagen. Für diese Demo liegen keine gemessenen Einsparungen vor. Bei einem Einzelfall kann das Vorbereiten der Unterlagen und Prüfen des Entwurfs ebenso lange dauern wie die manuelle Erstellung.

## Weitere Anwendungsfälle in der Produktionsqualität

Die Beispiele zeigen mögliche Anwendungen des Ansatzes. Die Demo setzt das Prozessaudit um.

| Anwendungsfall | Mögliche Unterstützung durch KI und feste Prüfregeln | Entscheidung der Fachkraft |
|---|---|---|
| Wareneingangsprüfung | Wareneingang und Prüfprotokoll der passenden Charge und Zeichnungsrevision zuordnen und fehlende Prüfergebnisse markieren. | Über den Umgang mit der Charge anhand der Prüfnachweise entscheiden. |
| Produktionslenkungsplan prüfen | Abweichende Prüfmerkmalsnummern oder Revisionsstände im Produktionslenkungsplan und in zugehörigen Arbeitsanweisungen markieren. | Bewerten, ob die geplanten Kontrollen das Prozessrisiko abdecken, und Änderungen freigeben. |
| Kundenreklamation und 8D | Problembeschreibung und Zeitverlauf aus Reklamationsdaten, Prüfergebnissen und Sofortmaßnahmen vorbereiten. | Umfang und Ursache bestätigen und die Wirksamkeit der Maßnahmen bewerten. |
| Korrekturmaßnahmen nachverfolgen | Maßnahmenstatus zusammenfassen und Nachweise aus Folgeprüfungen zuordnen. | Entscheiden, ob die Nachweise den Abschluss rechtfertigen. |

## Offline ausführen

Im Hauptverzeichnis des Repositorys mit Python 3.10 oder höher ausführen. Die gespeicherten Beispiele verwenden die Python-Standardbibliothek und lokale JSON-Dateien.

| Befehl | Erwartetes Ergebnis |
|---|---|
| `python audit_demo.py examples/draft-old-revision.json` | `BLOCKED`. Für die fiktive Charge gilt Revision 6. |
| `python audit_demo.py examples/draft.json` | `AWAITING_REVIEW`. Die Verweise stimmen mit den bereitgestellten Unterlagen überein. |
| `python -m unittest discover -s tests -v` | Fünf Tests bestehen. Sie decken acht ungültige Entwürfe und alle drei Adapter mit simulierten Antworten ab. |

## Entwurf mit Claude, Codex oder Gemini erstellen

Die gewünschte CLI installieren und sich anmelden. Jeder Befehl sendet dieselbe [KI-Anleitung](skills/audit-evidence-drafting/SKILL.md) und dieselben [fiktiven Unterlagen](examples/packet.json) an den gewählten Anbieter.

```sh
python draft_with_ai.py claude --out claude-draft.json
python draft_with_ai.py codex --out codex-draft.json
python draft_with_ai.py gemini --out gemini-draft.json
```

Bei Erfolg wird eine neue JSON-Datei gespeichert und `AWAITING_REVIEW` ausgegeben. Ein blockierter Entwurf erzeugt keine Ausgabedatei. Rückgabecodes sind 0 für ausstehende fachliche Prüfung, 1 für einen blockierten Entwurf und 2 für einen CLI- oder Eingabefehler. Der Auditor bewertet, ob die Nachweise die Formulierung tragen.

CLI-Dokumentation [Claude Code](https://code.claude.com/docs/en/cli-reference), [Codex](https://developers.openai.com/codex/cli/reference) und [Gemini CLI](https://geminicli.com/docs/cli/headless/).

## Kommerzielle Lizenzierung von Trace System Development

Dieses Repository enthält eine eigenständige Demo, eine KI-Anleitung und Beispielprüfungen mit fiktiven Unterlagen. Die proprietären Schutzmechanismen und Validierungsprüfungen von Trace System Development können nach Fertigstellung des Produkts unter einer kommerziellen Lizenz erworben werden. Sie sollen das Risiko unbelegter KI-Aussagen senken.
TraceSystemDev.de
