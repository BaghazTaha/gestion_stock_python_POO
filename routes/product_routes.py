"""
Routes pour les produits
"""
from flask import render_template, request, redirect, url_for, flash, jsonify
from models.product import ProductModel
from models.category import CategoryModel
from models.stock import StockModel
from .base_routes import BaseRoutes


class ProductRoutes(BaseRoutes):
    """Gestion des routes des produits"""
    
    def __init__(self, mysql):
        """
        Initialise les routes des produits
        
        Args:
            mysql: Instance Flask-MySQL
        """
        self.mysql = mysql
        self.product_model = ProductModel(mysql)
        self.category_model = CategoryModel(mysql)
        self.stock_model = StockModel(mysql)
        super().__init__('products', __name__, url_prefix='/products')
    
    def register_routes(self):
        """Enregistre toutes les routes des produits"""
        
        @self.blueprint.route('/')
        @self.login_required
        def index():
            """Liste de tous les produits"""
            products = self.product_model.get_all()
            return render_template('products/list.html', products=products)
        
        @self.blueprint.route('/add', methods=['GET', 'POST'])
        @self.login_required
        def add():
            """Ajouter un nouveau produit"""
            if request.method == 'POST':
                category_id = request.form.get('category_id')
                name = request.form.get('name')
                reference = request.form.get('reference')
                description = request.form.get('description')
                price = request.form.get('price')
                quantity = request.form.get('quantity', 0)
                min_quantity = request.form.get('min_quantity', 0)
                
                if not all([name, reference, price]):
                    flash('Veuillez remplir tous les champs obligatoires', 'error')
                    categories = self.category_model.get_all()
                    return render_template('products/add.html', categories=categories)
                
                try:
                    self.product_model.create(
                        category_id, name, reference, description,
                        float(price), int(quantity), int(min_quantity)
                    )
                    flash('Produit ajouté avec succès', 'success')
                    return redirect(url_for('products.index'))
                except Exception as e:
                    flash(f'Erreur lors de l\'ajout : {str(e)}', 'error')
            
            categories = self.category_model.get_all()
            return render_template('products/add.html', categories=categories)
        
        @self.blueprint.route('/edit/<int:product_id>', methods=['GET', 'POST'])
        @self.login_required
        def edit(product_id):
            """Modifier un produit"""
            product = self.product_model.get_by_id(product_id)
            
            if not product:
                flash('Produit introuvable', 'error')
                return redirect(url_for('products.index'))
            
            if request.method == 'POST':
                data = {
                    'category_id': request.form.get('category_id'),
                    'name': request.form.get('name'),
                    'reference': request.form.get('reference'),
                    'description': request.form.get('description'),
                    'price': float(request.form.get('price')),
                    'quantity': int(request.form.get('quantity')),
                    'min_quantity': int(request.form.get('min_quantity'))
                }
                
                try:
                    self.product_model.update(product_id, **data)
                    flash('Produit modifié avec succès', 'success')
                    return redirect(url_for('products.index'))
                except Exception as e:
                    flash(f'Erreur lors de la modification : {str(e)}', 'error')
            
            categories = self.category_model.get_all()
            return render_template('products/edit.html', product=product, categories=categories)
        
        @self.blueprint.route('/delete/<int:product_id>', methods=['POST'])
        @self.login_required
        def delete(product_id):
            """Supprimer un produit"""
            try:
                self.product_model.delete(product_id)
                flash('Produit supprimé avec succès', 'success')
            except Exception as e:
                flash(f'Erreur lors de la suppression : {str(e)}', 'error')
            
            return redirect(url_for('products.index'))
        
        @self.blueprint.route('/view/<int:product_id>')
        @self.login_required
        def view(product_id):
            """Voir les détails d'un produit"""
            product = self.product_model.get_by_id(product_id)
            
            if not product:
                flash('Produit introuvable', 'error')
                return redirect(url_for('products.index'))
            
            # Récupérer l'historique du produit
            history = self.stock_model.get_product_history(product_id)
            
            return render_template('products/view.html', product=product, history=history)
        
        @self.blueprint.route('/low-stock')
        @self.login_required
        def low_stock():
            """Afficher les produits avec stock faible"""
            products = self.product_model.get_low_stock()
            return render_template('products/low_stock.html', products=products)
        
        @self.blueprint.route('/api/search')
        @self.login_required
        def api_search():
            """API pour rechercher des produits"""
            query = request.args.get('q', '')
            products = self.product_model.search(query)
            return jsonify(products)