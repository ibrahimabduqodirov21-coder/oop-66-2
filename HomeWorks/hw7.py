import sqlite3

connect = sqlite3.connect("store.db")
cursor = connect.cursor()

cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        price FLOAT NOT NULL,
        quantity INTEGER NOT NULL
        )
""")
connect.commit()

def create_product(name, price, quantity):
    cursor.execute(
        'INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)',
        (name, price, quantity)
    )
    connect.commit()
    print("Product created successfully")
# create_product("Phone", 20.00, 10)

def read_products():
    cursor.execute("SELECT * FROM products")
    data = cursor.fetchall()
    print(f"All products {data}")
# read_products()

def update_product(id, price):
    cursor.execute(
        'UPDATE products SET price = ? WHERE id = ?',
        (price, id)
    )
    connect.commit()
    print(f"Product updated {id} successfully")
update_product(1, 100.00)

def delete_product(id):
    cursor.execute(
        'DELETE FROM products WHERE id = ?',
        (id,)
    )
    connect.commit()
    print(f"Product deleted successfully")
#delete_product(2)

