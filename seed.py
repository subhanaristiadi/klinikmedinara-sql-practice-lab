"""Load the five source CSVs into an empty Medinara database in one transaction."""
import argparse
import csv
import os
from datetime import datetime
from getpass import getpass
from pathlib import Path

import psycopg2
from psycopg2 import sql
from psycopg2.extras import execute_values

ROOT = Path(__file__).resolve().parent
TABLES = ("patients", "doctors", "appointments", "diagnoses", "prescriptions")
DATES = {"dob", "registration_date", "appt_date", "prescribed_date"}


def parse_date(value):
    fmt = "%d/%m/%Y" if "/" in value else "%Y-%m-%d" if value[4] == "-" else "%d-%m-%Y"
    return datetime.strptime(value, fmt).date()


def project(row, columns):
    result = []
    for column in columns:
        source = "dob" if column == "birth_year" else column.removesuffix("_raw")
        value = row[source].strip() or None
        if value and source in DATES and not column.endswith("_raw"):
            value = parse_date(value)
            if column == "birth_year":
                value = value.year
        result.append(value)
    return result


def seed(connection, directory, reader_password):
    with connection, connection.cursor() as cur:
        cur.execute((ROOT / "schema.sql").read_text(encoding="utf-8"))
        for table in TABLES:
            identifier = sql.Identifier(table)
            cur.execute(sql.SQL("SELECT * FROM {} LIMIT 0").format(identifier))
            columns = [desc.name for desc in cur.description]
            with (directory / f"{table}.csv").open(encoding="utf-8-sig", newline="") as source:
                rows = [project(row, columns) for row in csv.DictReader(source)]
            execute_values(cur, sql.SQL("INSERT INTO {} VALUES %s").format(identifier), rows)
            print(f"{table}: {len(rows)}")

        cur.execute("CREATE ROLE medinara_reader LOGIN PASSWORD %s", (reader_password,))
        cur.execute("REVOKE CREATE ON SCHEMA public FROM PUBLIC")
        cur.execute("SELECT current_database()")
        database = sql.Identifier(cur.fetchone()[0])
        cur.execute(sql.SQL("REVOKE TEMPORARY ON DATABASE {} FROM PUBLIC").format(database))
        cur.execute("GRANT USAGE ON SCHEMA public TO medinara_reader")
        cur.execute("GRANT SELECT ON ALL TABLES IN SCHEMA public TO medinara_reader")
        cur.execute("ALTER ROLE medinara_reader SET default_transaction_read_only = on")
        cur.execute("ALTER ROLE medinara_reader SET statement_timeout = '10s'")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Directory containing the original five CSVs")
    args = parser.parse_args()
    dsn = os.getenv("MEDINARA_OWNER_URL") or getpass("Owner connection URL: ")
    password = os.getenv("MEDINARA_READER_PASSWORD") or getpass("New reader password: ")
    conn = psycopg2.connect(dsn, connect_timeout=15)
    try:
        seed(conn, args.directory, password)
    finally:
        conn.close()
