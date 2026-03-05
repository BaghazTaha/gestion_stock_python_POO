"""
Modèle pour gérer les produits
"""
from .base import BaseModel


class ProductModel(BaseModel):
    """Modèle pour gérer les produits"""
    
    def create(self, category_id, name, reference, description, price, quantity=0, min_quantity=0):
        """Créer un nouveau produit"""
        query = """
            INSERT INTO products 
            (category_id, name, reference, description, price, quantity, min_quantity) 
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        return self._execute_query(
            query, 
            (category_id, name, reference, description, price, quantity, min_quantity), 
            commit=True
        )
    
    def get_all(self):
        """Récupérer tous les produits avec leurs catégories"""
        query = """
            SELECT p.*, c.name as category_name 
            FROM products p 
            LEFT JOIN categories c ON p.category_id = c.id 
            ORDER BY p.created_at DESC
        """
        return self._execute_query(query, fetch_all=True) or []
    
    def get_by_id(self, product_id):
        """Récupérer un produit par son ID"""
        query = """
            SELECT p.*, c.name as category_name 
            FROM products p 
            LEFT JOIN categories c ON p.category_id = c.id 
            WHERE p.id = %s
        """
        return self._execute_query(query, (product_id,), fetch_one=True)
    
    def get_by_reference(self, reference):
        """Récupérer un produit par sa référence"""
        query = "SELECT * FROM products WHERE reference = %s"
        return self._execute_query(query, (reference,), fetch_one=True)
    
    def update(self, product_id, **kwargs):
        """Mettre à jour un produit"""
        allowed_fields = ['category_id', 'name', 'reference', 'description', 'price', 'quantity', 'min_quantity']
        updates = []
        params = []
        
        for field in allowed_fields:
            if field in kwargs and kwargs[field] is not None:
                updates.append(f"{field} = %s")
                params.append(kwargs[field])
        
        if not updates:
            return False
        
        params.append(product_id)
        query = f"UPDATE products SET {', '.join(updates)} WHERE id = %s"
        self._execute_query(query, tuple(params), commit=True)
        return True
    
    def delete(self, product_id):
        """Supprimer un produit"""
        query = "DELETE FROM products WHERE id = %s"
        self._execute_query(query, (product_id,), commit=True)
        return True
    
    def update_quantity(self, product_id, quantity_change):
        """Mettre à jour la quantité d'un produit"""
        query = "UPDATE products SET quantity = quantity + %s WHERE id = %s"
        self._execute_query(query, (quantity_change, product_id), commit=True)
        return True
    
    def get_low_stock(self):
        """Récupérer les produits avec un stock faible"""
        query = """
            SELECT p.*, c.name as category_name 
            FROM products p 
            LEFT JOIN categories c ON p.category_id = c.id 
            WHERE p.quantity <= p.min_quantity 
            ORDER BY p.quantity ASC
        """
        return self._execute_query(query, fetch_all=True) or []
    
    def search(self, query_text):
        """Rechercher des produits par nom ou référence"""
        query = """
            SELECT p.*, c.name as category_name 
            FROM products p 
            LEFT JOIN categories c ON p.category_id = c.id 
            WHERE p.name LIKE %s OR p.reference LIKE %s
            LIMIT 10
        """
        search_param = f'%{query_text}%'
        return self._execute_query(query, (search_param, search_param), fetch_all=True) or []