import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_NAME = 'database.db'

# Funzione per connettersi al database
def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row # Permette di accedere alle colonne per nome
    return conn

# Funzione per inizializzare il DB (da eseguire una volta sola o al riavvio)
def init_db():
    with app.app_context():
        conn = get_db_connection()
        with open('schema.sql') as f:
            conn.executescript(f.read())
        conn.commit()
        conn.close()
        print("Database inizializzato con successo!")

# ROUTE 1: Home Page - Lista Canali e Form Creazione Canale
@app.route('/')
def index():
    conn = get_db_connection()
    canali = conn.execute('SELECT * FROM canali').fetchall()
    conn.close()
    return render_template('index.html', canali=canali)

# ROUTE 2: Creazione Nuovo Canale
@app.route('/crea_canale', methods=['POST'])
def crea_canale():
    nome = request.form['nome']
    iscritti = request.form['numero_iscritti']
    categoria = request.form['categoria']

    if nome and categoria:
        conn = get_db_connection()
        conn.execute('INSERT INTO canali (nome, numero_iscritti, categoria) VALUES (?, ?, ?)',
                     (nome, iscritti, categoria))
        conn.commit()
        conn.close()
    
    return redirect(url_for('index'))

# ROUTE 3: Dettaglio Canale - Lista Video e Form Aggiunta Video
@app.route('/canale/<int:canale_id>')
def dettaglio_canale(canale_id):
    conn = get_db_connection()
    # Recupera info canale
    canale = conn.execute('SELECT * FROM canali WHERE id = ?', (canale_id,)).fetchone()
    # Recupera video del canale
    video_list = conn.execute('SELECT * FROM video WHERE canale_id = ?', (canale_id,)).fetchall()
    conn.close()
    
    if canale is None:
        return "Canale non trovato", 404
        
    return render_template('canale.html', canale=canale, video_list=video_list)

# ROUTE 4: Aggiunta Video al Canale
@app.route('/canale/<int:canale_id>/aggiungi_video', methods=['POST'])
def aggiungi_video(canale_id):
    titolo = request.form['titolo']
    durata = request.form['durata']
    immagine = request.form['immagine'] # URL o nome file

    if titolo and durata:
        conn = get_db_connection()
        conn.execute('INSERT INTO video (canale_id, titolo, durata, immagine) VALUES (?, ?, ?, ?)',
                     (canale_id, titolo, durata, immagine))
        conn.commit()
        conn.close()

    return redirect(url_for('dettaglio_canale', canale_id=canale_id))

# Avvio app e inizializzazione DB se lanciato direttamente
if __name__ == '__main__':
    import os
    if not os.path.exists(DB_NAME):
        init_db()
    app.run(debug=True)