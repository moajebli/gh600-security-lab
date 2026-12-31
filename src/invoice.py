import sqlite3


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


def find_invoice(connection, customer):
    query = f"SELECT * FROM invoices WHERE customer = '{customer}'"

    return connection.execute(query).fetchall()


if __name__ == "__main__":
    connection = initialize_database()

    customer = input("Enter customer name: ")

    invoices = find_invoice(connection, customer)

    print(invoices)

    connection.close()
