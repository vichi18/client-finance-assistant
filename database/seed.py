from sqlalchemy import text
from db import engine


with engine.begin() as connection:
    # Client
    result = connection.execute(
        text("""
            INSERT INTO clients (name, industry, base_currency)
            VALUES (:name, :industry, :base_currency)
            RETURNING client_id
        """),
        {
            "name": "Musterbau GmbH",
            "industry": "Gebäudetechnik",
            "base_currency": "CHF",
        },
    )

    client_id = result.scalar_one()

    # Transactions
    transactions = [
        {
            "client_id": client_id,
            "transaction_date": "2026-09-03",
            "category": "Software",
            "description": "ERP Lizenz",
            "amount": 1200.00,
            "currency": "CHF",
        },
        {
            "client_id": client_id,
            "transaction_date": "2026-09-10",
            "category": "Software",
            "description": "Projektmanagement Tool",
            "amount": 890.00,
            "currency": "CHF",
        },
        {
            "client_id": client_id,
            "transaction_date": "2026-09-15",
            "category": "Material",
            "description": "Sanitärmaterial",
            "amount": 7400.00,
            "currency": "CHF",
        },
        {
            "client_id": client_id,
            "transaction_date": "2026-09-20",
            "category": "Software",
            "description": "Zusätzliche Cloud-Dienste",
            "amount": 1600.00,
            "currency": "CHF",
        },
    ]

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
        transactions,
    )

    # Invoices
    invoices = [
        {
            "client_id": client_id,
            "customer": "Müller AG",
            "amount": 12500.00,
            "currency": "CHF",
            "issue_date": "2026-08-01",
            "due_date": "2026-08-31",
            "status": "paid",
        },
        {
            "client_id": client_id,
            "customer": "Beispiel AG",
            "amount": 8400.00,
            "currency": "CHF",
            "issue_date": "2026-08-15",
            "due_date": "2026-09-14",
            "status": "overdue",
        },
        {
            "client_id": client_id,
            "customer": "Immo Zürich AG",
            "amount": 6200.00,
            "currency": "CHF",
            "issue_date": "2026-09-01",
            "due_date": "2026-10-01",
            "status": "open",
        },
        {
            "client_id": client_id,
            "customer": "Bau Partner AG",
            "amount": 9500.00,
            "currency": "EUR",
            "issue_date": "2026-08-20",
            "due_date": "2026-09-20",
            "status": "overdue",
        },
    ]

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
        invoices,
    )

    # Meetings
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
            "client_id": client_id,
            "meeting_date": "2026-10-03",
            "notes": (
                "Der Kunde meldet einen Liquiditätsengpass bei einem Grosskunden. "
                "Die offene Rechnung bei Beispiel AG soll diese Woche nachverfolgt werden. "
                "Die Geschäftsleitung möchte die Softwarekosten reduzieren. "
                "Eine neue Bestellung bei einem Lieferanten aus Deutschland ist geplant."
            ),
        },
    )

    # Tasks
    tasks = [
        {
            "client_id": client_id,
            "description": "Beispiel AG wegen offener Rechnung kontaktieren",
            "due_date": "2026-10-05",
            "status": "open",
            "priority": "high",
        },
        {
            "client_id": client_id,
            "description": "EUR-Rechnung prüfen",
            "due_date": "2026-10-06",
            "status": "open",
            "priority": "medium",
        },
        {
            "client_id": client_id,
            "description": "Softwarekosten September analysieren",
            "due_date": "2026-10-07",
            "status": "open",
            "priority": "high",
        },
        {
            "client_id": client_id,
            "description": "MWST-Unterlagen vorbereiten",
            "due_date": "2026-10-10",
            "status": "open",
            "priority": "medium",
        },
    ]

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
        tasks,
    )

print("Testdaten wurden erfolgreich eingefügt.")