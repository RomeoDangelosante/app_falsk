# FlaskTube

Una semplice applicazione web per gestire canali video e relativi contenuti, costruita con **Flask** e **SQLite**.

## 📋 Descrizione

FlaskTube è un progetto educativo che permette di:
- **Creare canali** con nome, categoria e numero di iscritti
- **Aggiungere video** ai canali con titolo, durata e immagine di anteprima
- **Visualizzare** la lista completa di canali e i video relativi
- Interfaccia responsiva con **Bootstrap 5**

## 🚀 Tecnologie Utilizzate

- **Flask** - Framework web leggero in Python
- **SQLite** - Database relazionale
- **Bootstrap 5** - Framework CSS per responsive design
- **Jinja2** - Template engine (incluso in Flask)

## 📁 Struttura Progetto

```
video_app/
├── app.py              # Applicazione principale Flask
├── schema.sql          # Schema database con dati iniziali
├── database.db         # Database SQLite (generato al primo avvio)
├── requirements.txt    # Dipendenze Python
├── templates/
│   ├── base.html       # Template base con navbar
│   ├── index.html      # Homepage con lista canali
│   └── canale.html     # Pagina dettaglio canale
└── README.md           # Questo file
```

## 🔧 Installazione

### Prerequisiti
- Python 3.8+
- pip (gestore pacchetti Python)

### Procedura

1. **Clona il repository**
   ```bash
   git clone https://github.com/tuonome/FlaskTube.git
   cd FlaskTube
   ```

2. **Crea un ambiente virtuale** (opzionale ma consigliato)
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # Linux/Mac
   ```

3. **Installa le dipendenze**
   ```bash
   pip install -r requirements.txt
   ```

4. **Avvia l'applicazione**
   ```bash
   python app.py
   ```

5. **Accedi all'app**
   Apri il browser e vai a `http://localhost:5000`

## 📊 Database

Il database viene inizializzato automaticamente al primo avvio con:
- 3 canali di esempio (Tech Guru, Chef Stellato, Gaming Zone)
- 4 video distribuiti tra i canali

Per reimpostare il database, elimina il file `database.db` e riavvia l'app.

## 🎯 Funzionalità

### Routes Principali

| Route | Metodo | Descrizione |
|-------|--------|-------------|
| `/` | GET | Homepage - lista tutti i canali |
| `/crea_canale` | POST | Crea un nuovo canale |
| `/canale/<id>` | GET | Mostra dettagli canale e relativi video |
| `/canale/<id>/aggiungi_video` | POST | Aggiunge un video a un canale |

## 💡 Esempi di Utilizzo

### Creare un nuovo canale
Dalla homepage, compila il form "Crea Nuovo Canale" con:
- Nome canale
- Numero di iscritti
- Categoria

### Aggiungere un video
Dalla pagina del canale, compila il form "Carica Video" con:
- Titolo video
- Durata in secondi
- URL immagine di anteprima

## 🔒 Note di Sicurezza

Questo è un progetto educativo. Per uso in produzione:
- Implementa validazione input more robusta
- Usa ORM (SQLAlchemy) invece di SQL raw
- Aggiungi autenticazione utenti
- Configura HTTPS
- Implementa CSRF protection

## 📝 Licenza

MIT License - libero di usare, modificare e distribuire

## 👨‍💻 Autore

Progetto educativo creato per apprendere Flask e SQLite.

## 🤝 Contributi

I contributi sono benvenuti! Apri una Pull Request con i tuoi miglioramenti.

## 📧 Contatti

Per domande o suggerimenti, apri una Issue nel repository.

---

**Buon coding! 🚀**
