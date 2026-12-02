from sqlalchemy import text
from database.db import engine


def get_overdue_invoices(client_id):
    query = text("""
        SELECT
            invoice_id,
            customer,
            amount,
            currency,
            due_date
        FROM invoices
        WHERE client_id = :client_id
          AND status = 'overdue'
        ORDER BY due_date;
    """)

    with engine.connect() as connection:
        result = connection.execute(
            query,
            {"client_id": client_id}
        )

        return [dict(row._mapping) for row in result]


def get_open_tasks(client_id):
    query = text("""
        SELECT
            task_id,
            description,
            due_date,
            priority
        FROM tasks
        WHERE client_id = :client_id
          AND status = 'open'
        ORDER BY
            CASE
                WHEN priority = 'high' THEN 1
                WHEN priority = 'medium' THEN 2
                ELSE 3
            END,
            due_date;
    """)

    with engine.connect() as connection:
        result = connection.execute(
            query,
            {"client_id": client_id}
        )

        return [dict(row._mapping) for row in result]


def get_software_expenses(client_id):
    query = text("""
        SELECT
            SUM(amount) AS total_software_expenses
        FROM transactions
        WHERE client_id = :client_id
          AND category = 'Software';
    """)

    with engine.connect() as connection:
        result = connection.execute(
            query,
            {"client_id": client_id}
        )

        row = result.fetchone()

        return row._mapping["total_software_expenses"]


def get_latest_meeting(client_id):
    query = text("""
        SELECT
            meeting_date,
            notes
        FROM meetings
        WHERE client_id = :client_id
        ORDER BY meeting_date DESC
        LIMIT 1;
    """)

    with engine.connect() as connection:
        result = connection.execute(
            query,
            {"client_id": client_id}
        )

        row = result.fetchone()

        if row is None:
            return None

        return dict(row._mapping)


def get_client(client_id):
    query = text("""
        SELECT
            client_id,
            name,
            industry,
            base_currency
        FROM clients
        WHERE client_id = :client_id;
    """)

    with engine.connect() as connection:
        result = connection.execute(
            query,
            {"client_id": client_id}
        )

        row = result.fetchone()

        if row is None:
            return None

        return dict(row._mapping)


def get_all_invoices(client_id):
    query = text("""
        SELECT
            invoice_id,
            customer,
            amount,
            currency,
            issue_date,
            due_date,
            status
        FROM invoices
        WHERE client_id = :client_id
        ORDER BY due_date;
    """)

    with engine.connect() as connection:
        result = connection.execute(
            query,
            {"client_id": client_id}
        )

        return [dict(row._mapping) for row in result]


def get_all_transactions(client_id):
    query = text("""
        SELECT
            transaction_id,
            transaction_date,
            category,
            description,
            amount,
            currency
        FROM transactions
        WHERE client_id = :client_id
        ORDER BY transaction_date DESC;
    """)

    with engine.connect() as connection:
        result = connection.execute(
            query,
            {"client_id": client_id}
        )

        return [dict(row._mapping) for row in result]

def get_all_clients():
    query = text("""
        SELECT
            client_id,
            name,
            industry,
            base_currency
        FROM clients
        ORDER BY name;
    """)

    with engine.connect() as connection:
        result = connection.execute(query)

        return [dict(row._mapping) for row in result]


if __name__ == "__main__":
    client_id = 1

    print("\nALLE MANDANTEN")
    print(get_all_clients())

    print("\nÜBERFÄLLIGE RECHNUNGEN")
    print(get_overdue_invoices(client_id))

    print("\nOFFENE TASKS")
    print(get_open_tasks(client_id))

    print("\nSOFTWAREKOSTEN")
    print(get_software_expenses(client_id))

    print("\nLETZTES MEETING")
    print(get_latest_meeting(client_id))