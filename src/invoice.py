import sqlite3
from flask import Flask, request


def initialize_database():
    connection = sqlite3.connect(":memory:")

    connection.execute("""
        CREATE TABLE invoices (
            id INTEGER PRIMARY KEY,
            customer TEXT,
            amount REAL
        )
    """)

    connection.executemany(
        "INSERT INTO invoices VALUES (?, ?, ?)",
        [
            (1, "Customer A", 120.00),
            (2, "Customer B", 240.00),
            (3, "Customer C", 360.00)
        ]
    )

    return connection


# def find_invoice(connection, customer):
#     query = f"SELECT * FROM invoices WHERE customer = '{customer}'"

#     return connection.execute(query).fetchall()
def find_invoice(connection, customer):
    query = "SELECT * FROM invoices WHERE customer = ?"

    return connection.execute(query, (customer,)).fetchall()


""" if __name__ == "__main__":
    connection = initialize_database()

    customer = input("Enter customer name: ")

    invoices = find_invoice(connection, customer)

    print(invoices)

    connection.close() """

app = Flask(__name__)


@app.get("/invoices")
def search_invoices():
    customer = request.args.get("customer", "")

    connection = initialize_database()

    try:
        return {"invoices": find_invoice(connection, customer)}
    finally:
        connection.close()
