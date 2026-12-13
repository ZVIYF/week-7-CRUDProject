import mysql.connector
from fastapi import HTTPException


def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="kodkod",
        database="store_db"
    )
    return connection


def create_table():
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("""CREATE TABLE IF NOT EXISTS products (
id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(100) NOT NULL,
description VARCHAR(255) NOT NULL,
price DECIMAL(10,2) NOT NULL,
quantity INT NOT NULL,
category VARCHAR(50) NOT NULL,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)""")
        connection.commit()
    except Exception as e:
        print(e)
        print("Error: Somthing went wrong.")
    finally:
        connection.close()


def select_all_products():
    query = """SELECT * FROM products"""
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(query)
        res = cursor.fetchall()
    except Exception as error:
        return error.__dict__()
    else:
        return {"status_code": 200, "data": res}
    finally:
        connection.close()


def select_prooduct_by_id(product_id: int)-> dict:
    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM products WHERE id = %s;", (product_id,))
        res = cursor.fetchone()
        if not res:
            return {"status_code": 404,  "message": "Not found"}
        return {"status_code": 200, "data": res}
    finally:
        connection.close()


def add_product(product:dict)-> int:
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO products (name, description, price, quantity, category) VALUES(%s, %s, %s, %s, %s);", (product["name"], product["description"], product["price"], product["quantity"], product["category"]))
    connection.commit()
    res = cursor.lastrowid
    return {"status_code": 201, "id": res}
    connection.close()


def update_product(product_id: int, product: dict):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            "UPDATE products SET name = %s, description = %s, price = %s, quantity = %s, category = %s WHERE id = %s;",
            (product["name"], product["description"], product["price"], product["quantity"], product["category"], product_id)
        )
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Error: Product ID not found.")
        res = "Success."
        connection.commit()
    except Exception as error:
        return error.__dict__
    else:
        return {"status_code": 200, "data": res}
    finally:
        connection.close()
    

def delete_product(product_id: int):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM products WHERE id = %s;",(product_id,))
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404,  detail="Error: Product ID not found.")
        res = "Success."
        connection.commit()
    except Exception as error:
        return error.__dict__
    else:
        return {"status_code": 200, "data": res}
    finally:
        connection.close()
