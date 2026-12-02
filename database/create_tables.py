from pathlib import Path

from sqlalchemy import text
from db import engine


schema_path = Path(__file__).with_name("schema.sql")

with open(schema_path, "r", encoding="utf-8") as file:
    schema_sql = file.read()

with engine.begin() as connection:
    for statement in schema_sql.split(";"):
        statement = statement.strip()

        if statement:
            connection.execute(text(statement))

print("Tabellen wurden erstellt.")