"""
Application Flask - Gestion de Stock
Approche orientée objet complète
"""
from flask import Flask, render_template, session, redirect, url_for
from flask_mysqldb import MySQL
from config import Config

# Models
from models.product import ProductModel
from models.category import CategoryModel
from models.supplier import SupplierModel
from models.stock import StockModel

# Routes
from routes.auth_routes import AuthRoutes
from routes.product_routes import ProductRoutes
from routes.category_routes import CategoryRoutes
from routes.supplier_routes import SupplierRoutes
from routes.stock_routes import StockRoutes


class StockManagementApp:
    """
    Classe principale de l'application de gestion de stock
    
    Cette classe gère l'initialisation complète de l'application Flask,
    l'enregistrement des routes, des modèles et des gestionnaires d'erreurs.
    """
    
    def __init__(self):
        """
        Initialise l'application Flask et tous ses composants
        """
        # Création de l'application Flask
        self.app = Flask(__name__)
        self.app.config.from_object(Config)
        
        # Initialisation de MySQL
        self.mysql = MySQL(self.app)
        
        # Initialisation des modèles
        self._init_models()
        
        # Enregistrement des routes
        self._register_blueprints()
        
        # Enregistrement des routes principales
        self._register_main_routes()
        
        # Gestion des erreurs
        self._register_error_handlers()
    
    def _init_models(self):
        """
        Initialise tous les modèles de l'application
        """
        self.product_model = ProductModel(self.mysql)
        self.category_model = CategoryModel(self.mysql)
        self.supplier_model = SupplierModel(self.mysql)
        self.stock_model = StockModel(self.mysql)


    def _register_blueprints(self):
        """
        Enregistre tous les blueprints (routes) de l'application
        
        Crée les instances de chaque classe de routes et les enregistre
        dans l'application Flask avec leurs préfixes d'URL respectifs.
        """
        # Création des instances de routes avec injection de dépendance MySQL
        auth_routes = AuthRoutes(self.mysql)
        product_routes = ProductRoutes(self.mysql)
        category_routes = CategoryRoutes(self.mysql)
        supplier_routes = SupplierRoutes(self.mysql)
        stock_routes = StockRoutes(self.mysql)
        
        # Enregistrement des blueprints dans l'application
        # auth_routes -> /auth/*
        self.app.register_blueprint(auth_routes.get_blueprint())
        
        # product_routes -> /products/*
        self.app.register_blueprint(product_routes.get_blueprint())
        
        # category_routes -> /categories/*
        self.app.register_blueprint(category_routes.get_blueprint())
        
        # supplier_routes -> /suppliers/*
        self.app.register_blueprint(supplier_routes.get_blueprint())
        
        # stock_routes -> /stock/*
        self.app.register_blueprint(stock_routes.get_blueprint())
    
    def _register_main_routes(self):
        """
        Enregistre les routes principales de l'application
        
        Inclut la page d'accueil (/) et le tableau de bord (/dashboard)
        """
        
        @self.app.route('/')
        def index():
            """
            Page d'accueil
            
            Redirige vers le dashboard si l'utilisateur est connecté,
            sinon redirige vers la page de connexion.
            """
            if 'user_id' in session:
                return redirect(url_for('dashboard'))
            return redirect(url_for('auth.login'))
        
        @self.app.route('/dashboard')
        def dashboard():
            """
            Page du tableau de bord
            
            Affiche les statistiques principales :
            - Nombre total de produits, catégories, fournisseurs
            - Stock total
            - Produits avec stock faible
            - Derniers mouvements de stock
            
            Returns:
                Template du dashboard avec toutes les statistiques
            """
            # Vérification de l'authentification
            if 'user_id' not in session:
                return redirect(url_for('auth.login'))
            
            # Récupération des statistiques via des requêtes directes
            cursor = self.mysql.connection.cursor()
            
            try:
                # Statistique 1 : Total des catégories
                cursor.execute("SELECT COUNT(*) as total FROM categories")
                total_categories = cursor.fetchone()['total']
                
                # Statistique 2 : Total des fournisseurs
                cursor.execute("SELECT COUNT(*) as total FROM suppliers")
                total_suppliers = cursor.fetchone()['total']
                
                # Statistique 3 : Total des produits
                cursor.execute("SELECT COUNT(*) as total FROM products")
                total_products = cursor.fetchone()['total']
                
                # Statistique 4 : Total du stock (somme des quantités)
                cursor.execute("SELECT SUM(quantity) as total FROM products")
                result = cursor.fetchone()
                total_stock = result['total'] if result['total'] is not None else 0
                
            finally:
                cursor.close()
            
            # Récupération des produits avec stock faible (via le modèle)
            # Limite à 5 produits pour l'affichage du dashboard
            low_stock_products = self.product_model.get_low_stock()[:5]
            
            # Récupération des 10 derniers mouvements de stock
            recent_movements = self.stock_model.get_movements(limit=10)
            
            # Rendu du template avec toutes les données
            return render_template(
                'dashboard.html',
                total_products=total_products,
                total_categories=total_categories,
                total_suppliers=total_suppliers,
                total_stock=total_stock,
                low_stock_products=low_stock_products,
                recent_movements=recent_movements
            )
        
    def _register_error_handlers(self):
        """
        Enregistre les gestionnaires d'erreurs personnalisés
        
        Gère les erreurs HTTP courantes (404, 500) avec des pages
        personnalisées pour améliorer l'expérience utilisateur.
        """
        
        @self.app.errorhandler(404)
        def not_found(error):
            """
            Gestionnaire d'erreur 404 - Page non trouvée
            
            Args:
                error: L'objet erreur généré par Flask
            
            Returns:
                Tuple (template, code HTTP)
            """
            return render_template('404.html'), 404
        
        @self.app.errorhandler(500)
        def internal_error(error):
            """
            Gestionnaire d'erreur 500 - Erreur serveur interne
            
            Args:
                error: L'objet erreur généré par Flask
            
            Returns:
                Tuple (template, code HTTP)
            """
            # En cas d'erreur de base de données, on peut rollback
            try:
                self.mysql.connection.rollback()
            except:
                pass
            
            return render_template('500.html'), 500
        
        @self.app.errorhandler(403)
        def forbidden(error):
            """
            Gestionnaire d'erreur 403 - Accès interdit
            
            Args:
                error: L'objet erreur généré par Flask
            
            Returns:
                Redirection vers le dashboard avec un message d'erreur
            """
            from flask import flash
            flash('Accès non autorisé', 'error')
            return redirect(url_for('dashboard'))
        
    
    def get_app(self):
        """
        Retourne l'instance de l'application Flask
        
        Utile pour les tests ou l'intégration avec d'autres frameworks
        
        Returns:
            Flask: L'instance de l'application Flask
        """
        return self.app
    
    def run(self, debug=True, host='0.0.0.0', port=5000):
        """
        Lance l'application Flask
        
        Args:
            debug (bool): Active le mode debug (rechargement auto, messages détaillés)
            host (str): Adresse IP sur laquelle écouter (0.0.0.0 = toutes les interfaces)
            port (int): Port sur lequel écouter
        """
        print("=" * 60)
        print("🚀 Application de Gestion de Stock - Démarrage")
        print("=" * 60)
        print(f"📍 Serveur: http://{host}:{port}")
        print(f"🔧 Mode debug: {'Activé' if debug else 'Désactivé'}")
        print(f"🔐 Base de données: {self.app.config['MYSQL_DB']}")
        print("=" * 60)
        print("\n✅ L'application est prête !\n")
        
        self.app.run(debug=debug, host=host, port=port)


# ============================================================================
# POINT D'ENTRÉE DE L'APPLICATION
# ============================================================================

def create_app():
    """
    Factory function pour créer l'application
    
    Utile pour les tests unitaires et l'intégration continue
    
    Returns:
        StockManagementApp: Instance de l'application
    """
    return StockManagementApp()


if __name__ == '__main__':
    """
    Point d'entrée principal de l'application
    
    Crée et lance l'application en mode développement
    """
    # Création de l'instance de l'application
    stock_app = StockManagementApp()
    
    # Lancement du serveur de développement
    # En production, utiliser un serveur WSGI comme Gunicorn ou uWSGI
    stock_app.run(
        debug=True,      # Mode debug activé pour le développement
        host='0.0.0.0',  # Accessible depuis toutes les interfaces réseau
        port=5000        # Port par défaut
    )

    