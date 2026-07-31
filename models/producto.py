import sqlite3

def conectar():
    conn = sqlite3.connect('productos.db')
    conn.row_factory = sqlite3.Row
    return conn

def inicializar():
    conn = conectar()
    conn.execute('''CREATE TABLE IF NOT EXISTS productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        precio REAL NOT NULL,
        stock INTEGER NOT NULL,
        categoria TEXT
    )''')
    conn.commit()
    conn.close()

def obtener_todos():
    conn = conectar()
    productos = conn.execute('SELECT * FROM productos').fetchall()
    conn.close()
    return productos

def obtener_por_id(id):
    conn = conectar()
    p = conn.execute('SELECT * FROM productos WHERE id=?', (id,)).fetchone()
    conn.close()
    return p

def crear(nombre, precio, stock, categoria):
    conn = conectar()
    conn.execute('INSERT INTO productos (nombre, precio, stock, categoria) VALUES (?, ?, ?, ?)',
                (nombre, precio, stock, categoria))
    conn.commit()
    conn.close()

def actualizar(id, nombre, precio, stock, categoria):
    conn = conectar()
    conn.execute('UPDATE productos SET nombre=?, precio=?, stock=?, categoria=? WHERE id=?',
                (nombre, precio, stock, categoria, id))
    conn.commit()
    conn.close()

def eliminar(id):
    conn = conectar()
    conn.execute('DELETE FROM productos WHERE id=?', (id,))
    conn.commit()
    conn.close()
