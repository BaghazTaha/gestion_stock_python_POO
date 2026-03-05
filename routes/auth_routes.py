"""
Routes pour l'authentification
"""
from flask import render_template, request, redirect, url_for, session, flash
from models.user import UserModel
from .base_routes import BaseRoutes


class AuthRoutes(BaseRoutes):
    """Gestion des routes d'authentification"""
    
    def __init__(self, mysql):
        """
        Initialise les routes d'authentification
        
        Args:
            mysql: Instance Flask-MySQL
        """
        self.mysql = mysql
        self.user_model = UserModel(mysql)
        super().__init__('auth', __name__, url_prefix='/auth')
    
    def register_routes(self):
        """Enregistre toutes les routes d'authentification"""
        
        @self.blueprint.route('/login', methods=['GET', 'POST'])
        def login():
            """Page de connexion"""
            if 'user_id' in session:
                return redirect(url_for('dashboard'))
            
            if request.method == 'POST':
                username = request.form.get('username')
                password = request.form.get('password')
                
                if not username or not password:
                    flash('Veuillez remplir tous les champs', 'error')
                    return render_template('login.html')
                
                user = self.user_model.authenticate(username, password)
                
                if user:
                    session['user_id'] = user['id']
                    session['username'] = user['username']
                    session['role'] = user['role']
                    flash(f'Bienvenue {user["username"]} !', 'success')
                    return redirect(url_for('dashboard'))
                else:
                    flash('Nom d\'utilisateur ou mot de passe incorrect', 'error')
            
            return render_template('login.html')
        
        @self.blueprint.route('/logout')
        def logout():
            """Déconnexion"""
            session.clear()
            flash('Vous êtes déconnecté', 'info')
            return redirect(url_for('auth.login'))
        
        @self.blueprint.route('/register', methods=['GET', 'POST'])
        @self.admin_required
        def register():
            """Page d'inscription (uniquement pour les admins)"""
            if request.method == 'POST':
                username = request.form.get('username')
                password = request.form.get('password')
                role = request.form.get('role', 'employee')
                
                if not username or not password:
                    flash('Veuillez remplir tous les champs', 'error')
                    return render_template('register.html')
                
                try:
                    self.user_model.create(username, password, role)
                    flash('Utilisateur créé avec succès', 'success')
                    return redirect(url_for('auth.users'))
                except Exception as e:
                    flash(f'Erreur lors de la création : {str(e)}', 'error')
            
            return render_template('register.html')
        
        @self.blueprint.route('/users')
        @self.admin_required
        def users():
            """Liste des utilisateurs (admin uniquement)"""
            all_users = self.user_model.get_all()
            return render_template('users.html', users=all_users)
        
        @self.blueprint.route('/users/delete/<int:user_id>', methods=['POST'])
        @self.admin_required
        def delete_user(user_id):
            """Supprimer un utilisateur"""
            if user_id == session.get('user_id'):
                flash('Vous ne pouvez pas supprimer votre propre compte', 'error')
                return redirect(url_for('auth.users'))
            
            try:
                self.user_model.delete(user_id)
                flash('Utilisateur supprimé avec succès', 'success')
            except Exception as e:
                flash(f'Erreur lors de la suppression : {str(e)}', 'error')
            
            return redirect(url_for('auth.users'))