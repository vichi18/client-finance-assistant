from sqlalchemy import text
from database.db import engine


def create_client(connection, name, industry, base_currency="CHF"):
    result = connection.execute(
        text("""
            INSERT INTO clients (name, industry, base_currency)
            VALUES (:name, :industry, :base_currency)
            RETURNING client_id
        """),
        {
            "name": name,
            "industry": industry,
            "base_currency": base_currency,
        },
    )

    return result.scalar_one()


with engine.begin() as connection:

    # --------------------------------
    # Mandant 2: AlpenTech AG
    # --------------------------------
    alpen_id = create_client(
        connection,
        "AlpenTech AG",
        "IT Services",
        "CHF"
    )

    connection.execute(
        text("""
            INSERT INTO invoices (
                client_id,
                customer,
                amount,
                currency,
                issue_date,
                due_date,
                status
            )
            VALUES (
                :client_id,
                :customer,
                :amount,
                :currency,
                :issue_date,
                :due_date,
                :status
            )
        """),
        [
            {
                "client_id": alpen_id,
                "customer": "Digital Solutions AG",
                "amount": 15000.00,
                "currency": "CHF",
                "issue_date": "2026-09-01",
                "due_date": "2026-09-30",
                "status": "overdue",
            },
            {
                "client_id": alpen_id,
                "customer": "Cloud Partner GmbH",
                "amount": 7200.00,
                "currency": "CHF",
                "issue_date": "2026-09-20",
                "due_date": "2026-10-20",
                "status": "open",
            },
        ],
    )

    connection.execute(
        text("""
            INSERT INTO transactions (
                client_id,
                transaction_date,
                category,
                description,
                amount,
                currency
            )
            VALUES (
                :client_id,
                :transaction_date,
                :category,
                :description,
                :amount,
                :currency
            )
        """),
        [
            {
                "client_id": alpen_id,
                "transaction_date": "2026-09-05",
                "category": "Software",
                "description": "Cloud Infrastruktur",
                "amount": 2800.00,
                "currency": "CHF",
            },
            {
                "client_id": alpen_id,
                "transaction_date": "2026-09-12",
                "category": "Software",
                "description": "Monitoring Plattform",
                "amount": 1300.00,
                "currency": "CHF",
            },
        ],
    )

    connection.execute(
        text("""
            INSERT INTO meetings (
                client_id,
                meeting_date,
                notes
            )
            VALUES (
                :client_id,
                :meeting_date,
                :notes
            )
        """),
        {
            "client_id": alpen_id,
            "meeting_date": "2026-10-02",
            "notes": (
                "Ein wichtiger Kunde zahlt verspätet. "
                "Die Geschäftsleitung möchte die Cloud-Kosten prüfen. "
                "Ein neues Kundenprojekt soll im Oktober starten."
            ),
        },
    )

    connection.execute(
        text("""
            INSERT INTO tasks (
                client_id,
                description,
                due_date,
                status,
                priority
            )
            VALUES (
                :client_id,
                :description,
                :due_date,
                :status,
                :priority
            )
        """),
        [
            {
                "client_id": alpen_id,
                "description": "Digital Solutions AG kontaktieren",
                "due_date": "2026-10-05",
                "status": "open",
                "priority": "high",
            },
            {
                "client_id": alpen_id,
                "description": "Cloud-Kosten analysieren",
                "due_date": "2026-10-08",
                "status": "open",
                "priority": "medium",
            },
        ],
    )

    # --------------------------------
    # Mandant 3: Meier Gastro GmbH
    # --------------------------------
    gastro_id = create_client(
        connection,
        "Meier Gastro GmbH",
        "Gastronomie",
        "CHF"
    )

    connection.execute(
        text("""
            INSERT INTO invoices (
                client_id,
                customer,
                amount,
                currency,
                issue_date,
                due_date,
                status
            )
            VALUES (
                :client_id,
                :customer,
                :amount,
                :currency,
                :issue_date,
                :due_date,
                :status
            )
        """),
        [
            {
                "client_id": gastro_id,
                "customer": "Event Zürich GmbH",
                "amount": 4800.00,
                "currency": "CHF",
                "issue_date": "2026-08-25",
                "due_date": "2026-09-24",
                "status": "overdue",
            },
            {
                "client_id": gastro_id,
                "customer": "Hotel Central AG",
                "amount": 6300.00,
                "currency": "CHF",
                "issue_date": "2026-09-15",
                "due_date": "2026-10-15",
                "status": "open",
            },
        ],
    )

    connection.execute(
        text("""
            INSERT INTO transactions (
                client_id,
                transaction_date,
                category,
                description,
                amount,
                currency
            )
            VALUES (
                :client_id,
                :transaction_date,
                :category,
                :description,
                :amount,
                :currency
            )
        """),
        [
            {
                "client_id": gastro_id,
                "transaction_date": "2026-09-04",
                "category": "Software",
                "description": "Kassensystem",
                "amount": 450.00,
                "currency": "CHF",
            },
            {
                "client_id": gastro_id,
                "transaction_date": "2026-09-18",
                "category": "Material",
                "description": "Lebensmittel Einkauf",
                "amount": 3900.00,
                "currency": "CHF",
            },
        ],
    )

    connection.execute(
        text("""
            INSERT INTO meetings (
                client_id,
                meeting_date,
                notes
            )
            VALUES (
                :client_id,
                :meeting_date,
                :notes
            )
        """),
        {
            "client_id": gastro_id,
            "meeting_date": "2026-10-01",
            "notes": (
                "Der Umsatz im September lag unter Erwartung. "
                "Offene Rechnungen sollen schneller nachverfolgt werden. "
                "Die Personalkosten sollen im Oktober überprüft werden."
            ),
        },
    )

    connection.execute(
        text("""
            INSERT INTO tasks (
                client_id,
                description,
                due_date,
                status,
                priority
            )
            VALUES (
                :client_id,
                :description,
                :due_date,
                :status,
                :priority
            )
        """),
        [
            {
                "client_id": gastro_id,
                "description": "Event Zürich GmbH mahnen",
                "due_date": "2026-10-05",
                "status": "open",
                "priority": "high",
            },
            {
                "client_id": gastro_id,
                "description": "Personalkosten analysieren",
                "due_date": "2026-10-09",
                "status": "open",
                "priority": "medium",
            },
        ],
    )

print("Weitere Mandanten wurden erfolgreich eingefügt.")