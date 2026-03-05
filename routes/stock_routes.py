"""
Routes pour la gestion du stock
"""
from flask import render_template, request, redirect, url_for, flash
from models.stock import StockModel
from models.product import ProductModel
from models.supplier import SupplierModel
from .base_routes import BaseRoutes


class StockRoutes(BaseRoutes):
    """Gestion des routes du stock"""
    
    def __init__(self, mysql):
        """
        Initialise les routes du stock
        
        Args:
            mysql: Instance Flask-MySQL
        """
        self.mysql = mysql
        self.stock_model = StockModel(mysql)
        self.product_model = ProductModel(mysql)
        self.supplier_model = SupplierModel(mysql)
        super().__init__('stock', __name__, url_prefix='/stock')
    
    def register_routes(self):
        """Enregistre toutes les routes du stock"""
        
        @self.blueprint.route('/')
        @self.login_required
        def index():
            """Page principale du stock - affiche les mouvements"""
            movements = self.stock_model.get_movements(limit=50)
            return render_template('stock/movements.html', movements=movements)
        
        @self.blueprint.route('/entries')
        @self.login_required
        def entries():
            """Liste des entrées de stock"""
            entries = self.stock_model.get_all_entries(limit=100)
            return render_template('stock/entries.html', entries=entries)
        
        @self.blueprint.route('/exits')
        @self.login_required
        def exits():
            """Liste des sorties de stock"""
            exits = self.stock_model.get_all_exits(limit=100)
            return render_template('stock/exits.html', exits=exits)
        
        @self.blueprint.route('/add-entry', methods=['GET', 'POST'])
        @self.login_required
        def add_entry():
            """Ajouter une entrée de stock"""
            if request.method == 'POST':
                product_id = request.form.get('product_id')
                supplier_id = request.form.get('supplier_id')
                quantity = request.form.get('quantity')
                
                if not product_id or not quantity:
                    flash('Veuillez remplir tous les champs obligatoires', 'error')
                    products = self.product_model.get_all()
                    suppliers = self.supplier_model.get_all()
                    return render_template('stock/add_entry.html', products=products, suppliers=suppliers)
                
                try:
                    quantity = int(quantity)
                    if quantity <= 0:
                        raise ValueError("La quantité doit être positive")
                    
                    self.stock_model.add_entry(product_id, supplier_id if supplier_id else None, quantity)
                    flash(f'Entrée de stock ajoutée avec succès ({quantity} unités)', 'success')
                    return redirect(url_for('stock.entries'))
                except ValueError as e:
                    flash(f'Erreur : {str(e)}', 'error')
                except Exception as e:
                    flash(f'Erreur lors de l\'ajout : {str(e)}', 'error')
            
            products = self.product_model.get_all()
            suppliers = self.supplier_model.get_all()
            return render_template('stock/add_entry.html', products=products, suppliers=suppliers)
        
        @self.blueprint.route('/add-exit', methods=['GET', 'POST'])
        @self.login_required
        def add_exit():
            """Ajouter une sortie de stock"""
            if request.method == 'POST':
                product_id = request.form.get('product_id')
                quantity = request.form.get('quantity')
                reason = request.form.get('reason')
                
                if not product_id or not quantity:
                    flash('Veuillez remplir tous les champs obligatoires', 'error')
                    products = self.product_model.get_all()
                    return render_template('stock/add_exit.html', products=products)
                
                try:
                    quantity = int(quantity)
                    if quantity <= 0:
                        raise ValueError("La quantité doit être positive")
                    
                    self.stock_model.add_exit(product_id, quantity, reason)
                    flash(f'Sortie de stock ajoutée avec succès ({quantity} unités)', 'success')
                    return redirect(url_for('stock.exits'))
                except ValueError as e:
                    flash(f'Erreur : {str(e)}', 'error')
                except Exception as e:
                    flash(f'Erreur lors de l\'ajout : {str(e)}', 'error')
            
            products = self.product_model.get_all()
            return render_template('stock/add_exit.html', products=products)
        
        @self.blueprint.route('/report')
        @self.login_required
        def report():
            """Rapport de stock"""
            stats = self.stock_model.get_statistics()
            low_stock = self.product_model.get_low_stock()
            
            return render_template('stock/report.html',
                                 total_products=stats['total_products'],
                                 total_value=stats['total_value'],
                                 total_units=stats['total_units'],
                                 low_stock=low_stock,
                                 stock_by_category=stats['stock_by_category'],
                                 recent_entries=stats['recent_entries'],
                                 recent_exits=stats['recent_exits'])