from flask import Flask, render_template, request, redirect, url_for
import psycopg2 # Librería para interactuar con PostgreSQL
import os 
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# --- DATABASE CONECTION ---
def get_db_connection():
    """Create and return a conection to the DB PostgreSQL."""
    try:
        conn = psycopg2.connect(
            database=os.environ.get("DB_NAME"),
            user=os.environ.get("DB_USER"),
            password=os.environ.get("DB_PASS"),
            host=os.environ.get("DB_HOST")
        )
        return conn
    except psycopg2.Error as e:
        print(f"Error to connect to PostgreSQL: {e}")
        return None

# =======================================================
# 1. GET - Show all products
# =======================================================
@app.route('/')
def index():
    conn = get_db_connection()
    if conn is None:
        return "Error with the db conection", 500

    cur = conn.cursor()
    
    cur.execute('SELECT * FROM products ORDER BY id_product DESC;')
    products = cur.fetchall() 
    
    cur.close()
    conn.close()
    
    # Send the products to the template
    return render_template('index.html', products=products)

# =======================================================
# 2. POST - Process form to add a new product
# =======================================================
@app.route('/create', methods=['POST'])
def create_product():
    name = request.form['name']
    price = request.form['price']

    conn = get_db_connection()
    if conn is None:
        return "Error with the db conection", 500
        
    cur = conn.cursor()
    
    cur.execute('INSERT INTO products (name, price) VALUES (%s, %s)', (name, price))
    
    conn.commit()
    cur.close()
    conn.close()
    
    return redirect(url_for('index'))

# =======================================================
# 3. UPDATE - Show form to edit and process the edition
# =======================================================

# Show form to edit
@app.route('/edit/<int:id_product>', methods=['GET'])
def edit_product(id_product):
    conn = get_db_connection()
    if conn is None:
        return "Error with the db conection", 500
        
    cur = conn.cursor()
    # Select the product to edit
    cur.execute('SELECT * FROM products WHERE id_product = %s', (str(id_product),))
    product = cur.fetchone()
    
    cur.close()
    conn.close()
    
    # Use the same template as index but pass the product to edit
    return render_template('index.html', product_to_edit=product, products=[])

# Proccess the edition
@app.route('/update/<int:id_product>', methods=['POST'])
def update_product(id_product):
    name = request.form['name']
    price = request.form['price']

    conn = get_db_connection()
    if conn is None:
        return "Error with the db conection", 500
        
    cur = conn.cursor()
    cur.execute('UPDATE products SET name = %s, price = %s WHERE id_product = %s', (name, price, str(id_product)))
    
    conn.commit()
    cur.close()
    conn.close()
    
    return redirect(url_for('index'))

# =======================================================
# 4. DELETE - delete a product
# =======================================================
@app.route('/delete/<int:id_product>', methods=['POST'])
def delete_product(id_product):
    conn = get_db_connection()
    if conn is None:
        return "Error with the db conection", 500
        
    cur = conn.cursor()
    cur.execute('DELETE FROM products WHERE id_product = %s', (str(id_product),))
    
    conn.commit()
    cur.close()
    conn.close()
    
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)