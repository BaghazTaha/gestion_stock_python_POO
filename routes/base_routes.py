"""
Classe de base pour toutes les routes
"""
from flask import Blueprint, session, redirect, url_for, flash
from functools import wraps


class BaseRoutes:
    """Classe de base pour toutes les routes"""
    
    def __init__(self, name, import_name, url_prefix=''):
        """
        Initialise la route de base
        
        Args:
            name: Nom du blueprint
            import_name: Nom du module
            url_prefix: Préfixe d'URL
        """
        self.blueprint = Blueprint(name, import_name, url_prefix=url_prefix)
        self.register_routes()
    
    @staticmethod
    def login_required(f):
        """Décorateur pour vérifier si l'utilisateur est connecté"""
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                flash('Veuillez vous connecter', 'error')
                return redirect(url_for('auth.login'))
            return f(*args, **kwargs)
        return decorated_function
    
    @staticmethod
    def admin_required(f):
        """Décorateur pour vérifier si l'utilisateur est admin"""
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                flash('Veuillez vous connecter', 'error')
                return redirect(url_for('auth.login'))
            if session.get('role') != 'admin':
                flash('Accès non autorisé', 'error')
                return redirect(url_for('dashboard'))
            return f(*args, **kwargs)
        return decorated_function
    
    def register_routes(self):
        """Méthode abstraite pour enregistrer les routes"""
        pass
    
    def get_blueprint(self):
        """Retourne le blueprint"""
        return self.blueprint