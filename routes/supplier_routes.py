"""
Routes pour les fournisseurs
"""
from flask import render_template, request, redirect, url_for, flash
from models.supplier import SupplierModel
from .base_routes import BaseRoutes


class SupplierRoutes(BaseRoutes):
    """Gestion des routes des fournisseurs"""
    
    def __init__(self, mysql):
        """
        Initialise les routes des fournisseurs
        
        Args:
            mysql: Instance Flask-MySQL
        """
        self.mysql = mysql
        self.supplier_model = SupplierModel(mysql)
        super().__init__('suppliers', __name__, url_prefix='/suppliers')
    
    def register_routes(self):
        """Enregistre toutes les routes des fournisseurs"""
        
        @self.blueprint.route('/')
        @self.login_required
        def index():
            """Liste de tous les fournisseurs"""
            suppliers = self.supplier_model.get_all()
            return render_template('suppliers/list.html', suppliers=suppliers)
        
        @self.blueprint.route('/add', methods=['GET', 'POST'])
        @self.login_required
        def add():
            """Ajouter un nouveau fournisseur"""
            if request.method == 'POST':
                name = request.form.get('name')
                phone = request.form.get('phone')
                email = request.form.get('email')
                address = request.form.get('address')
                
                if not name:
                    flash('Le nom du fournisseur est obligatoire', 'error')
                    return render_template('suppliers/add.html')
                
                try:
                    self.supplier_model.create(name, phone, email, address)
                    flash('Fournisseur ajouté avec succès', 'success')
                    return redirect(url_for('suppliers.index'))
                except Exception as e:
                    flash(f'Erreur lors de l\'ajout : {str(e)}', 'error')
            
            return render_template('suppliers/add.html')
        
        @self.blueprint.route('/edit/<int:supplier_id>', methods=['GET', 'POST'])
        @self.login_required
        def edit(supplier_id):
            """Modifier un fournisseur"""
            supplier = self.supplier_model.get_by_id(supplier_id)
            
            if not supplier:
                flash('Fournisseur introuvable', 'error')
                return redirect(url_for('suppliers.index'))
            
            if request.method == 'POST':
                name = request.form.get('name')
                phone = request.form.get('phone')
                email = request.form.get('email')
                address = request.form.get('address')
                
                if not name:
                    flash('Le nom du fournisseur est obligatoire', 'error')
                    return render_template('suppliers/edit.html', supplier=supplier)
                
                try:
                    self.supplier_model.update(supplier_id, name, phone, email, address)
                    flash('Fournisseur modifié avec succès', 'success')
                    return redirect(url_for('suppliers.index'))
                except Exception as e:
                    flash(f'Erreur lors de la modification : {str(e)}', 'error')
            
            return render_template('suppliers/edit.html', supplier=supplier)
        
        @self.blueprint.route('/delete/<int:supplier_id>', methods=['POST'])
        @self.login_required
        def delete(supplier_id):
            """Supprimer un fournisseur"""
            try:
                self.supplier_model.delete(supplier_id)
                flash('Fournisseur supprimé avec succès', 'success')
            except Exception as e:
                flash(f'Erreur lors de la suppression : {str(e)}', 'error')
            
            return redirect(url_for('suppliers.index'))
        
        @self.blueprint.route('/view/<int:supplier_id>')
        @self.login_required
        def view(supplier_id):
            """Voir les détails d'un fournisseur"""
            supplier = self.supplier_model.get_by_id(supplier_id)
            
            if not supplier:
                flash('Fournisseur introuvable', 'error')
                return redirect(url_for('suppliers.index'))
            
            # Récupérer les entrées de stock de ce fournisseur
            entries = self.supplier_model.get_entries(supplier_id)
            
            return render_template('suppliers/view.html', supplier=supplier, entries=entries)