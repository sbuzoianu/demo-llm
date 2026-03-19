import sqlite3

def get_db_connection():
    conn = sqlite3.connect('produse.db')
    # sqlite3.Row permite accesarea randurilor ca într-un dicționar: row['nume']
    conn.row_factory = sqlite3.Row 
    return conn

def init_db():
    # Conectare la baza de date (se creează dacă nu există)
    conn = sqlite3.connect('produse.db')
    cursor = conn.cursor()

    # Creăm tabelul
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS produse (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nume TEXT NOT NULL,
            pret REAL NOT NULL
        )
    ''')

    # Verificăm dacă avem deja date, ca să nu le duplicăm la fiecare rulare
    cursor.execute("SELECT COUNT(*) FROM produse")
    if cursor.fetchone()[0] == 0:
        produse_initiale = [
            ("Laptop", 3500),
            ("Mouse", 150)
        ]
        cursor.executemany("INSERT INTO produse (nume, pret) VALUES (?, ?)", produse_initiale)
        print("Datele inițiale au fost inserate.")

    conn.commit()
    conn.close()
    print("Baza de date a fost configurată cu succes.")

if __name__ == "__main__":
    init_db()