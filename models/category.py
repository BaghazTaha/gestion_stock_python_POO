"""
Modèle pour gérer les catégories
"""
from .base import BaseModel


class CategoryModel(BaseModel):
    """Modèle pour gérer les catégories de produits"""
    
    def create(self, name, description=None):
        """Créer une nouvelle catégorie"""
        query = "INSERT INTO categories (name, description) VALUES (%s, %s)"
        return self._execute_query(query, (name, description), commit=True)
    
    def get_all(self):
        """Récupérer toutes les catégories"""
        query = "SELECT * FROM categories ORDER BY name ASC"
        return self._execute_query(query, fetch_all=True) or []
    
    def get_by_id(self, category_id):
        """Récupérer une catégorie par son ID"""
        query = "SELECT * FROM categories WHERE id = %s"
        return self._execute_query(query, (category_id,), fetch_one=True)
    
    def update(self, category_id, name=None, description=None):
        """Mettre à jour une catégorie"""
        updates = []
        params = []
        
        if name:
            updates.append("name = %s")
            params.append(name)
        if description is not None:
            updates.append("description = %s")
            params.append(description)
        
        if not updates:
            return False
        
        params.append(category_id)
        query = f"UPDATE categories SET {', '.join(updates)} WHERE id = %s"
        self._execute_query(query, tuple(params), commit=True)
        return True
    
    def delete(self, category_id):
        """Supprimer une catégorie"""
        query = "DELETE FROM categories WHERE id = %s"
        self._execute_query(query, (category_id,), commit=True)
        return True
    
    def get_products_count(self, category_id):
        """Compter le nombre de produits dans une catégorie"""
        query = "SELECT COUNT(*) as count FROM products WHERE category_id = %s"
        result = self._execute_query(query, (category_id,), fetch_one=True)
        return result['count'] if result else 0
    
    def get_products(self, category_id):
        """Récupérer tous les produits d'une catégorie"""
        query = """
            SELECT * FROM products 
            WHERE category_id = %s 
            ORDER BY name ASC
        """
        return self._execute_query(query, (category_id,), fetch_all=True) or []