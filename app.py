from flask import Flask, jsonify, request, Response
from database.db import get_db_connection  # Importăm funcția din db.py

app = Flask(__name__, template_folder="templates")

produse = [
    {"id": 1, "nume": "Laptop", "pret": 3500},
    {"id": 2, "nume": "Mouse", "pret": 150}
]

@app.route('/produse', methods=['GET']) 
def get_produse():
    return jsonify({"date": produse, "frate": produse})

@app.route('/produs/<int:produs_id>', methods=['GET'])
def get_produs(produs_id):
    rezultat = [p for p in produse if p['id'] == produs_id]
    if len(rezultat) == 0:
        return jsonify({"eroare": "Produsul nu a fost găsit"}), 404
    return jsonify(rezultat[0])

@app.route('/add_produs/', methods=['POST'])
def add_produs():
    nou_produs = {
        "id": len(produse) + 1,
        "nume": request.json['nume'],
        "pret": request.json['pret']
    }
    produse.append(nou_produs)
    return jsonify(nou_produs), 201


@app.route('/add_produs_to_db', methods=['POST']) 
def add_produs():
    date_noi = request.get_json()
    nume = date_noi.get('nume')
    pret = date_noi.get('pret')

    if not nume or not pret:
        return jsonify({"eroare": "Lipsesc date (nume sau pret)"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO produse (nume, pret) VALUES (?, ?)', (nume, pret))
    noul_id = cursor.lastrowid # Obținem ID-ul generat automat de SQLite
    conn.commit()
    conn.close()

    return jsonify({"id": noul_id, "nume": nume, "pret": pret}), 201

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)

