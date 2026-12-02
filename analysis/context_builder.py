from analysis.finance_analysis import (
    get_client,
    get_overdue_invoices,
    get_open_tasks,
    get_software_expenses,
    get_latest_meeting,
)

from api.exchange_rates import get_exchange_rate


def build_client_context(client_id=1):
    client = get_client(client_id)

    if client is None:
        raise ValueError(f"Mandant mit ID {client_id} wurde nicht gefunden.")

    overdue_invoices = get_overdue_invoices(client_id)
    open_tasks = get_open_tasks(client_id)
    software_expenses = get_software_expenses(client_id) or 0
    latest_meeting = get_latest_meeting(client_id)

    eur_chf_rate = get_exchange_rate("EUR", "CHF")

    invoice_lines = []

    for invoice in overdue_invoices:
        amount = float(invoice["amount"])
        currency = invoice["currency"]

        if currency == "EUR":
            amount_chf = amount * eur_chf_rate

            invoice_lines.append(
                f"- {invoice['customer']}: "
                f"{amount:.2f} EUR "
                f"(ca. {amount_chf:.2f} CHF), "
                f"fällig am {invoice['due_date']}"
            )
        else:
            invoice_lines.append(
                f"- {invoice['customer']}: "
                f"{amount:.2f} {currency}, "
                f"fällig am {invoice['due_date']}"
            )

    if not invoice_lines:
        invoice_lines.append("- Keine überfälligen Rechnungen.")

    task_lines = []

    for task in open_tasks:
        task_lines.append(
            f"- [{task['priority']}] "
            f"{task['description']} "
            f"(fällig am {task['due_date']})"
        )

    if not task_lines:
        task_lines.append("- Keine offenen Aufgaben.")

    meeting_text = "Keine Meetinginformationen vorhanden."

    if latest_meeting:
        meeting_text = (
            f"Datum: {latest_meeting['meeting_date']}\n"
            f"{latest_meeting['notes']}"
        )

    context = f"""
MANDANT
Name: {client["name"]}
Branche: {client["industry"]}
Basiswährung: {client["base_currency"]}

ÜBERFÄLLIGE RECHNUNGEN
{chr(10).join(invoice_lines)}

SOFTWAREKOSTEN
Gesamte erfasste Softwarekosten: {float(software_expenses):.2f} CHF

OFFENE AUFGABEN
{chr(10).join(task_lines)}

LETZTES MEETING
{meeting_text}

EXTERNE LIVE-DATEN
Aktueller EUR/CHF-Wechselkurs: {eur_chf_rate}
""".strip()

    return context


if __name__ == "__main__":
    print(build_client_context())