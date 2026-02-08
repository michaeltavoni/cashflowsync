from dotenv import load_dotenv
import os

class Config():
    ENVPATH = os.path.join(os.path.dirname(__file__), '..', 'instance', '.env')
    if os.path.exists(ENVPATH):
        load_dotenv(ENVPATH)
        DATABASE = os.getenv('DATABASE')
    else:
        print('ERRORE! Nessun .env trovato')
