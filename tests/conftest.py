import os

# server.py lädt beim Import die echte .env; ein roter Test würde das Passwort in die pytest-Ausgabe schreiben
os.environ.update(BERICHTSHEFT_ENV=os.devnull, BLOK_USERNAME="test", BLOK_PASSWORD="test")
