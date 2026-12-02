import pandas as pd
import streamlit as st

from analysis.finance_analysis import (
    get_client,
    get_all_clients,
    get_all_invoices,
    get_all_transactions,
    get_overdue_invoices,
    get_open_tasks,
    get_software_expenses,
    get_latest_meeting,
)
from analysis.context_builder import build_client_context
from api.exchange_rates import get_exchange_rate
from ai.claude_client import analyse_client


st.set_page_config(
    page_title="Client Finance Intelligence",
    page_icon="📊",
    layout="wide"
)

clients = get_all_clients()

client_options = {
    client["name"]: client["client_id"]
    for client in clients
}

selected_client_name = st.selectbox(
    "Mandant auswählen",
    options=list(client_options.keys())
)

CLIENT_ID = client_options[selected_client_name]


# -----------------------------
# Daten laden
# -----------------------------

client = get_client(CLIENT_ID)
invoices = get_all_invoices(CLIENT_ID)
transactions = get_all_transactions(CLIENT_ID)
overdue_invoices = get_overdue_invoices(CLIENT_ID)
open_tasks = get_open_tasks(CLIENT_ID)
software_expenses = get_software_expenses(CLIENT_ID) or 0
latest_meeting = get_latest_meeting(CLIENT_ID)

eur_chf_rate = get_exchange_rate("EUR", "CHF")


# -----------------------------
# Titel
# -----------------------------

st.title("Client Finance Intelligence")

st.caption(
    "Prototyp für die Zusammenführung von Finanzdaten, "
    "Aufgaben, Meetinginformationen und AI-gestützter Analyse."
)

if client:
    st.header(client["name"])
    st.write(
        f"**Branche:** {client['industry']}  |  "
        f"**Basiswährung:** {client['base_currency']}"
    )


# -----------------------------
# Kennzahlen berechnen
# -----------------------------

overdue_total_chf = 0

for invoice in overdue_invoices:
    amount = float(invoice["amount"])

    if invoice["currency"] == "EUR":
        overdue_total_chf += amount * eur_chf_rate
    else:
        overdue_total_chf += amount


# -----------------------------
# KPI-Bereich
# -----------------------------

st.subheader("Aktuelle Übersicht")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Überfällige Rechnungen",
    len(overdue_invoices)
)

col2.metric(
    "Überfälliger Betrag",
    f"CHF {overdue_total_chf:,.2f}"
)

col3.metric(
    "Offene Aufgaben",
    len(open_tasks)
)

col4.metric(
    "Softwarekosten",
    f"CHF {float(software_expenses):,.2f}"
)


st.write(
    f"**Live EUR/CHF:** {eur_chf_rate:.4f}"
)


# -----------------------------
# Rohdaten
# -----------------------------

st.divider()

st.header("1. Ausgangsdaten")

st.write(
    "Diese Informationen liegen vor, bevor sie für eine "
    "Mandantenanalyse zusammengeführt werden."
)


# Rechnungen

st.subheader("Rechnungen")

invoice_df = pd.DataFrame(invoices)

if not invoice_df.empty:
    st.dataframe(
        invoice_df,
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("Keine Rechnungen vorhanden.")


# Transaktionen

st.subheader("Transaktionen")

transaction_df = pd.DataFrame(transactions)

if not transaction_df.empty:
    st.dataframe(
        transaction_df,
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("Keine Transaktionen vorhanden.")


# Aufgaben

st.subheader("Offene Aufgaben")

tasks_df = pd.DataFrame(open_tasks)

if not tasks_df.empty:
    st.dataframe(
        tasks_df,
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("Keine offenen Aufgaben vorhanden.")


# Meeting

st.subheader("Letztes Meeting")

if latest_meeting:
    st.write(
        f"**Datum:** {latest_meeting['meeting_date']}"
    )

    st.info(
        latest_meeting["notes"]
    )
else:
    st.info("Keine Meetinginformationen vorhanden.")


# -----------------------------
# Context Engineering
# -----------------------------

st.divider()

st.header("2. Aufbereiteter AI-Kontext")

st.write(
    "Die Anwendung wählt relevante Daten aus und strukturiert "
    "sie für das Sprachmodell."
)

context = build_client_context(CLIENT_ID)

with st.expander("AI-Kontext anzeigen"):
    st.code(context)


# -----------------------------
# Claude Analyse
# -----------------------------

st.divider()

st.header("3. AI-Mandantenanalyse")

st.write(
    "Claude erhält nur den aufbereiteten Kontext. "
    "Die finanzielle Berechnung selbst erfolgt vorher mit Python und SQL."
)

if st.button(
    "Mandant analysieren",
    type="primary"
):
    with st.spinner("Claude analysiert den Mandanten..."):
        try:
            analysis = analyse_client(context)

            st.success("Analyse abgeschlossen")
            st.subheader("Ergebnis der AI-Analyse")

            st.markdown(analysis)

        except Exception as error:
            st.error(
                f"Fehler bei der AI-Analyse: {error}"
            )


# -----------------------------
# Mehrwert
# -----------------------------

st.divider()

st.header("Mehrwert des Prototyps")

st.markdown("""
**Vorher**

- Rechnungsdaten liegen als einzelne Datensätze vor
- Transaktionen müssen separat geprüft werden
- Meetingnotizen enthalten unstrukturierte Informationen
- Aufgaben befinden sich in einer eigenen Liste
- externe Daten müssen zusätzlich recherchiert werden

**Nachher**

- relevante Informationen werden automatisch zusammengeführt
- SQL und Python berechnen verlässliche Kennzahlen
- externe Live-Daten werden integriert
- relevante Informationen werden als AI-Kontext strukturiert
- Claude erstellt daraus eine kompakte Übersicht
- offene Punkte können schneller priorisiert werden
""")