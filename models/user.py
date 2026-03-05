"""
Modèle pour gérer les utilisateurs
"""
import bcrypt
from .base import BaseModel


class UserModel(BaseModel):
    """Modèle pour gérer les utilisateurs et l'authentification"""
    
    @staticmethod
    def hash_password(password):
        """Hasher un mot de passe"""
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
    
    @staticmethod
    def check_password(password, hashed):
        """Vérifier un mot de passe"""
        return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
    
    def create(self, username, password, role='employee'):
        """Créer un nouvel utilisateur"""
        hashed_password = self.hash_password(password)
        query = "INSERT INTO users (username, password, role) VALUES (%s, %s, %s)"
        return self._execute_query(query, (username, hashed_password, role), commit=True)
    
    def get_by_username(self, username):
        """Récupérer un utilisateur par son nom d'utilisateur"""
        query = "SELECT * FROM users WHERE username = %s"
        return self._execute_query(query, (username,), fetch_one=True)
    
    def get_by_id(self, user_id):
        """Récupérer un utilisateur par son ID"""
        query = "SELECT * FROM users WHERE id = %s"
        return self._execute_query(query, (user_id,), fetch_one=True)
    
    def get_all(self):
        """Récupérer tous les utilisateurs"""
        query = "SELECT id, username, role, created_at FROM users ORDER BY created_at DESC"
        return self._execute_query(query, fetch_all=True) or []
    
    def update(self, user_id, username=None, password=None, role=None):
        """Mettre à jour un utilisateur"""
        updates = []
        params = []
        
        if username:
            updates.append("username = %s")
            params.append(username)
        if password:
            updates.append("password = %s")
            params.append(self.hash_password(password))
        if role:
            updates.append("role = %s")
            params.append(role)
        
        if not updates:
            return False
        
        params.append(user_id)
        query = f"UPDATE users SET {', '.join(updates)} WHERE id = %s"
        self._execute_query(query, tuple(params), commit=True)
        return True
    
    def delete(self, user_id):
        """Supprimer un utilisateur"""
        query = "DELETE FROM users WHERE id = %s"
        self._execute_query(query, (user_id,), commit=True)
        return True
    
    def authenticate(self, username, password):
        """Authentifier un utilisateur"""
        user = self.get_by_username(username)
        if user and self.check_password(password, user['password']):
            return user
        return None