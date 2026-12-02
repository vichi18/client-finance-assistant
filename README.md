# Client Finance Intelligence Assistant

**Ein KI-gestützter Prototyp zur Zusammenführung, Analyse und Aufbereitung von Mandanten- und Finanzdaten.**

`Python` · `PostgreSQL` · `SQLAlchemy` · `Streamlit` · `REST API` · `Claude API`

## Projektüberblick

In einem Treuhandumfeld liegen relevante Mandanteninformationen häufig in unterschiedlichen Datenquellen vor: Rechnungen, Transaktionen, offene Aufgaben und Meetingnotizen müssen zusammengeführt und ausgewertet werden, bevor sich daraus konkrete nächste Schritte ableiten lassen.

Der Client Finance Intelligence Assistant demonstriert, wie dieser Prozess durch eine zentrale Anwendung unterstützt werden kann. Finanzdaten werden aus einer relationalen Datenbank abgefragt, mit externen Wechselkursdaten ergänzt und mithilfe von Python und SQL aufbereitet. Ein strukturierter Kontext dient anschliessend als Grundlage für eine KI-gestützte Mandantenanalyse.

Das Projekt verbindet Wirtschaftsinformatik, Softwareentwicklung, Datenbankdesign, Business Analytics und die Integration von Large Language Models (LLMs).

## Funktionen

| Funktion | Beschreibung |
| --- | --- |
| Mandantenauswahl | Wechsel zwischen den in der Datenbank hinterlegten Mandanten. |
| KPI-Dashboard | Übersicht über überfällige Rechnungen, offene Beträge, offene Aufgaben und erfasste Softwarekosten. |
| Finanzdaten | Darstellung von Rechnungen und Transaktionen in tabellarischer Form. |
| Aufgaben und Meetings | Anzeige offener, priorisierter Aufgaben sowie der letzten Meetingnotizen. |
| Währungsumrechnung | Abruf aktueller verfügbarer EUR/CHF-Referenzkurse über die Frankfurter API. |
| Context Engineering | Auswahl und strukturierte Aufbereitung relevanter Mandanteninformationen für das Sprachmodell. |
| KI-Mandantenanalyse | Analyse der aufbereiteten Informationen über die Claude API mit Risiken und priorisierten nächsten Schritten. |

## Screenshots

<!-- Optional: Sobald die Screenshots im Repository liegen, die folgenden Zeilen entkommentieren.
### Dashboard
![Dashboard mit Mandantenauswahl und Kennzahlen](docs/screenshots/dashboard.png)

### KI-Mandantenanalyse
![Beispiel einer KI-gestützten Mandantenanalyse](docs/screenshots/ai-analysis.png)
-->

Die Streamlit-Oberfläche vereint Mandantenauswahl, Finanzkennzahlen, Ausgangsdaten und KI-gestützte Analyse in einer zentralen Ansicht.

## Technische Architektur

```mermaid
flowchart TD
    UI[Streamlit UI] --> ANALYSIS[Python / SQLAlchemy<br/>Finanzdaten und Kennzahlen]
    ANALYSIS --> DB[(PostgreSQL)]
    UI --> FX[Wechselkursmodul]
    FX --> API[Frankfurter REST API]
    UI --> CONTEXT[Context Builder]
    CONTEXT --> ANALYSIS
    CONTEXT --> FX
    CONTEXT --> AI[Claude API Integration]
    AI --> UI
```

Das Diagramm zeigt die logischen Abhängigkeiten der Anwendung in vereinfachter Form. Die KI-Analyse wird erst nach einer Benutzeraktion ausgelöst.

### Designprinzip: Berechnung und Interpretation trennen

Ein zentraler Ansatz ist die Trennung von Finanzdatenverarbeitung und KI-gestützter Interpretation:

1. **Datenzugriff:** SQL-Abfragen lesen die relevanten Mandanteninformationen aus PostgreSQL.
2. **Berechnung:** Python verarbeitet die Daten und rechnet EUR-Beträge anhand des abgerufenen Wechselkurses in CHF um.
3. **Kontextaufbereitung:** Der Context Builder strukturiert überfällige Rechnungen, Softwarekosten, offene Aufgaben, Meetinginformationen und den Wechselkurs.
4. **Interpretation:** Claude erhält diesen Kontext und erstellt eine kompakte Analyse der Situation.
5. **Darstellung:** Streamlit zeigt die Kennzahlen, Ausgangsdaten, den aufbereiteten KI-Kontext und die Analyse an.

Das Sprachmodell übernimmt damit nicht die primäre finanzielle Berechnung. Die Trennung macht die Herkunft der Kennzahlen nachvollziehbarer und ermöglicht eine gezieltere Überprüfung der KI-Ausgaben. Sie garantiert jedoch nicht, dass alle Berechnungen oder generierten Aussagen fehlerfrei sind.

## Relationales Datenmodell

```mermaid
erDiagram
    CLIENTS ||--o{ TRANSACTIONS : has
    CLIENTS ||--o{ INVOICES : has
    CLIENTS ||--o{ MEETINGS : has
    CLIENTS ||--o{ TASKS : has
    CLIENTS {
        int client_id PK
        varchar name
        varchar industry
        varchar base_currency
    }
    TRANSACTIONS {
        int transaction_id PK
        int client_id FK
        date transaction_date
        varchar category
        numeric amount
        varchar currency
    }
    INVOICES {
        int invoice_id PK
        int client_id FK
        varchar customer
        numeric amount
        varchar currency
        date due_date
        varchar status
    }
    MEETINGS {
        int meeting_id PK
        int client_id FK
        date meeting_date
        text notes
    }
    TASKS {
        int task_id PK
        int client_id FK
        text description
        date due_date
        varchar status
        varchar priority
    }
```

Die fünf Tabellen sind über `client_id` miteinander verbunden. Das Diagramm bildet die wichtigsten Attribute ab; das vollständige Schema befindet sich in [`database/schema.sql`](database/schema.sql).

## Technologie-Stack

| Technologie | Einsatzbereich |
| --- | --- |
| Python | Anwendungslogik, Datenverarbeitung und Kontextaufbereitung |
| Streamlit | Interaktive Weboberfläche und KPI-Dashboard |
| PostgreSQL | Relationale Speicherung der Mandanten- und Finanzdaten |
| SQLAlchemy / psycopg2 | Datenbankverbindung und Ausführung von SQL-Abfragen |
| pandas | Tabellarische Aufbereitung der Daten |
| requests / Frankfurter API | Integration externer Wechselkursdaten |
| Anthropic SDK / Claude API | KI-gestützte Interpretation des strukturierten Kontexts |
| python-dotenv | Laden lokaler Konfigurationsvariablen |
| Git / GitHub | Versionsverwaltung |

## Projektstruktur

```text
client-finance-assistant/
├── ai/
│   └── claude_client.py
├── analysis/
│   ├── context_builder.py
│   └── finance_analysis.py
├── api/
│   └── exchange_rates.py
├── database/
│   ├── db.py
│   ├── schema.sql
│   ├── create_tables.py
│   ├── seed.py
│   └── seed_more_clients.py
├── app.py
├── requirements.txt
└── .gitignore
```

Die Aufteilung in Datenbankzugriff, Analyse, API-Integration, KI-Anbindung und Benutzeroberfläche trennt Verantwortlichkeiten innerhalb des Prototyps.

## Lokale Installation

### Voraussetzungen

- Python in einer mit den Abhängigkeiten kompatiblen Version
- PostgreSQL mit einer laufenden Instanz und einer vorhandenen, leeren Demo-Datenbank
- Git
- Internetverbindung für den Wechselkursabruf
- Anthropic API-Key und Zugriff auf ein geeignetes Claude-Modell für die KI-Analyse

### 1. Repository klonen

```bash
git clone https://github.com/vichi18/client-finance-assistant.git
cd client-finance-assistant
```

### 2. Virtuelle Umgebung erstellen und aktivieren

```bash
python -m venv .venv
```

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source .venv/bin/activate
```

```bash
python -m pip install -r requirements.txt
```

### 3. Lokale Konfiguration erstellen

Im Projektverzeichnis eine Datei namens `.env` erstellen und die Platzhalter durch die eigenen lokalen Zugangsdaten ersetzen:

```dotenv
DB_HOST=localhost
DB_PORT=5432
DB_NAME=client_finance_demo
DB_USER=demo_user
DB_PASSWORD=YOUR_LOCAL_PASSWORD

ANTHROPIC_API_KEY=YOUR_API_KEY
CLAUDE_MODEL=YOUR_SUPPORTED_MODEL_ID
```

Datenbank und Benutzer müssen bereits in PostgreSQL existieren. Der Benutzer benötigt die erforderlichen Rechte für die Demo-Datenbank. API-Key und Modell müssen zur verwendeten Claude API und den Parametern in `ai/claude_client.py` passen.

Die `.env` darf nicht veröffentlicht werden. Sie ist in der `.gitignore` ausgeschlossen.

### 4. Datenbank initialisieren

Alle Befehle aus dem Projektverzeichnis ausführen. Zunächst die Verbindung prüfen:

```bash
python database/db.py
```

Bei erfolgreicher Verbindung wird `(1,)` ausgegeben. Anschliessend das Datenbankschema anlegen:

```bash
python database/create_tables.py
```

Für eine neue, leere Demo-Datenbank können die bereitgestellten Testdaten eingefügt werden:

```bash
python database/seed.py
python -m database.seed_more_clients
```

**Hinweis:** Die Seed-Skripte fügen Datensätze ein und sollten nicht mehrfach auf derselben Demo-Datenbank ausgeführt werden, da sonst Duplikate entstehen können. Nicht auf produktiven Datenbanken ausführen.

### 5. Anwendung starten

```bash
python -m streamlit run app.py --server.address 127.0.0.1
```

Die Anwendung ist anschliessend lokal unter [http://localhost:8501](http://localhost:8501) erreichbar.

## KI-gestützte Analyse

Nach Auswahl eines Mandanten kann der generierte Kontext in der Oberfläche eingesehen werden. Über den Button **Mandant analysieren** wird der Kontext an die Claude API übermittelt.

Die Systemanweisung fordert eine kompakte Auswertung in vier Teilen:

- Aktuelle Situation
- Auffälligkeiten und Risiken
- Offene Aufgaben
- Priorisierte nächste Schritte

Das Modell wird angewiesen, sich auf die bereitgestellten Informationen zu beschränken und keine verbindliche Steuer- oder Rechtsberatung zu erteilen. KI-generierte Ergebnisse müssen dennoch fachlich geprüft werden.

## Business Value

Der Prototyp zeigt, wie sich verstreute Informationen in einer zentralen Übersicht zusammenführen lassen. Dadurch sollen manuelle Informationssuche, die Vorbereitung von Mandantengesprächen und die Priorisierung offener Aufgaben erleichtert werden.

Der wirtschaftliche Nutzen besteht im Konzept einer effizienteren Vorbereitung und Entscheidungsunterstützung. Eine tatsächlich erzielte Zeit- oder Kosteneinsparung wurde im Rahmen des Prototyps nicht quantifiziert.

## Sicherheit, Datenschutz und Grenzen

- Lokale Zugangsdaten werden über Umgebungsvariablen geladen und gehören nicht in das Repository.
- Für öffentliche Demonstrationen ausschliesslich fiktive oder angemessen anonymisierte Daten verwenden.
- Die KI-Funktion übermittelt ausgewählte Mandanteninformationen an einen externen API-Dienst; für den Prototyp nur fiktive Demodaten verwenden.
- Die Anwendung verfügt derzeit über keine produktionsreife Authentifizierung, Rollenverwaltung oder Zugriffstrennung zwischen Mandanten.
- Der Wechselkursabruf ist von der Verfügbarkeit der externen API abhängig. Referenzkurse sind keine garantierten Echtzeit-Handelskurse.
- Der Prototyp ist auf die demonstrierte EUR/CHF-Verarbeitung ausgerichtet und ersetzt weder Buchhaltungssoftware noch eine fachliche Finanz-, Steuer- oder Rechtsberatung.

## Weiterentwicklung

Mögliche nächste Schritte, die noch nicht als implementiert gelten:

- Authentifizierung und rollenbasierte Zugriffskontrolle
- Automatisierte Tests für SQL-Abfragen, Währungsumrechnung und Kontextaufbereitung
- Robusteres Fehlerhandling und Zwischenspeicherung externer Wechselkursdaten
- Erweiterung der Finanzkennzahlen und Währungslogik
- Strukturierte Validierung der KI-Antworten
- Reproduzierbare lokale Bereitstellung mit Docker

## Autor

**Victor Martin** – Wirtschaftsinformatiker (BSc), ZHAW

[Portfolio](https://victormartin.carrd.co/) · [GitHub](https://github.com/vichi18)
