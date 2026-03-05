"""
Routes pour les catégories
"""
from flask import render_template, request, redirect, url_for, flash
from models.category import CategoryModel
from .base_routes import BaseRoutes


class CategoryRoutes(BaseRoutes):
    """Gestion des routes des catégories"""
    
    def __init__(self, mysql):
        """
        Initialise les routes des catégories
        
        Args:
            mysql: Instance Flask-MySQL
        """
        self.mysql = mysql
        self.category_model = CategoryModel(mysql)
        super().__init__('categories', __name__, url_prefix='/categories')
    
    def register_routes(self):
        """Enregistre toutes les routes des catégories"""
        
        @self.blueprint.route('/')
        @self.login_required
        def index():
            """Liste de toutes les catégories"""
            categories = self.category_model.get_all()
            
            # Ajouter le nombre de produits pour chaque catégorie
            for category in categories:
                category['product_count'] = self.category_model.get_products_count(category['id'])
            
            return render_template('categories/list.html', categories=categories)
        
        @self.blueprint.route('/add', methods=['GET', 'POST'])
        @self.login_required
        def add():
            """Ajouter une nouvelle catégorie"""
            if request.method == 'POST':
                name = request.form.get('name')
                description = request.form.get('description')
                
                if not name:
                    flash('Le nom de la catégorie est obligatoire', 'error')
                    return render_template('categories/add.html')
                
                try:
                    self.category_model.create(name, description)
                    flash('Catégorie ajoutée avec succès', 'success')
                    return redirect(url_for('categories.index'))
                except Exception as e:
                    flash(f'Erreur lors de l\'ajout : {str(e)}', 'error')
            
            return render_template('categories/add.html')
        
        @self.blueprint.route('/edit/<int:category_id>', methods=['GET', 'POST'])
        @self.login_required
        def edit(category_id):
            """Modifier une catégorie"""
            category = self.category_model.get_by_id(category_id)
            
            if not category:
                flash('Catégorie introuvable', 'error')
                return redirect(url_for('categories.index'))
            
            if request.method == 'POST':
                name = request.form.get('name')
                description = request.form.get('description')
                
                if not name:
                    flash('Le nom de la catégorie est obligatoire', 'error')
                    return render_template('categories/edit.html', category=category)
                
                try:
                    self.category_model.update(category_id, name, description)
                    flash('Catégorie modifiée avec succès', 'success')
                    return redirect(url_for('categories.index'))
                except Exception as e:
                    flash(f'Erreur lors de la modification : {str(e)}', 'error')
            
            return render_template('categories/edit.html', category=category)
        
        @self.blueprint.route('/delete/<int:category_id>', methods=['POST'])
        @self.login_required
        def delete(category_id):
            """Supprimer une catégorie"""
            # Vérifier si la catégorie contient des produits
            product_count = self.category_model.get_products_count(category_id)
            
            if product_count > 0:
                flash(f'Impossible de supprimer cette catégorie car elle contient {product_count} produit(s)', 'error')
                return redirect(url_for('categories.index'))
            
            try:
                self.category_model.delete(category_id)
                flash('Catégorie supprimée avec succès', 'success')
            except Exception as e:
                flash(f'Erreur lors de la suppression : {str(e)}', 'error')
            
            return redirect(url_for('categories.index'))
        
        @self.blueprint.route('/view/<int:category_id>')
        @self.login_required
        def view(category_id):
            """Voir les détails d'une catégorie"""
            category = self.category_model.get_by_id(category_id)
            
            if not category:
                flash('Catégorie introuvable', 'error')
                return redirect(url_for('categories.index'))
            
            # Récupérer les produits de cette catégorie
            products = self.category_model.get_products(category_id)
            
            return render_template('categories/view.html', category=category, products=products)