"""
Script de lancement de l'application
Alternative à python app.py
"""
import os
from app import StockManagementApp


def main():
    """Lance l'application avec configuration selon l'environnement"""
    
    # Récupérer l'environnement
    env = os.getenv('FLASK_ENV', 'development')
    
    # Créer l'application
    stock_app = StockManagementApp()
    
    # Configuration selon l'environnement
    if env == 'production':
        # En production, utiliser un serveur WSGI (Gunicorn, uWSGI)
        print("⚠️  Mode production détecté")
        print("⚠️  Utilisez un serveur WSGI (Gunicorn, uWSGI) au lieu du serveur de développement")
        stock_app.run(debug=False, host='0.0.0.0', port=5000)
    else:
        # En développement
        stock_app.run(debug=True, host='0.0.0.0', port=5000)


if __name__ == '__main__':
    main()