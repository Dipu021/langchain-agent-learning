import sqlite3

conn = sqlite3.connect('SalesDB/sales.db')

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               customer_name TEXT NOT NULL,
               product_name TEXT NOT NULL,
               quantity INTEGER NOT NULL,
               price REAL NOT NULL,
               total REAL NOT NULL
               )
        """)

cursor.execute("""
               INSERT INTO sales (customer_name, product_name, quantity, price, total) VALUES
               ('Alice', 'Laptop', 1, 999.99, 999.99),
               ('Bob', 'Smartphone', 2, 499.99, 999.98),
               ('Charlie', 'Headphones', 3, 199.99, 599.97)
               """)

conn.commit()
conn.close()