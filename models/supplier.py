"""
Modèle pour gérer les fournisseurs
"""
from .base import BaseModel


class SupplierModel(BaseModel):
    """Modèle pour gérer les fournisseurs"""
    
    def create(self, name, phone=None, email=None, address=None):
        """Créer un nouveau fournisseur"""
        query = "INSERT INTO suppliers (name, phone, email, address) VALUES (%s, %s, %s, %s)"
        return self._execute_query(query, (name, phone, email, address), commit=True)
    
    def get_all(self):
        """Récupérer tous les fournisseurs"""
        query = "SELECT * FROM suppliers ORDER BY name ASC"
        return self._execute_query(query, fetch_all=True) or []
    
    def get_by_id(self, supplier_id):
        """Récupérer un fournisseur par son ID"""
        query = "SELECT * FROM suppliers WHERE id = %s"
        return self._execute_query(query, (supplier_id,), fetch_one=True)
    
    def update(self, supplier_id, name=None, phone=None, email=None, address=None):
        """Mettre à jour un fournisseur"""
        updates = []
        params = []
        
        if name:
            updates.append("name = %s")
            params.append(name)
        if phone is not None:
            updates.append("phone = %s")
            params.append(phone)
        if email is not None:
            updates.append("email = %s")
            params.append(email)
        if address is not None:
            updates.append("address = %s")
            params.append(address)
        
        if not updates:
            return False
        
        params.append(supplier_id)
        query = f"UPDATE suppliers SET {', '.join(updates)} WHERE id = %s"
        self._execute_query(query, tuple(params), commit=True)
        return True
    
    def delete(self, supplier_id):
        """Supprimer un fournisseur"""
        query = "DELETE FROM suppliers WHERE id = %s"
        self._execute_query(query, (supplier_id,), commit=True)
        return True
    
    def get_entries(self, supplier_id, limit=50):
        """Récupérer les entrées de stock d'un fournisseur"""
        query = """
            SELECT se.*, p.name as product_name, p.reference
            FROM stock_entries se
            JOIN products p ON se.product_id = p.id
            WHERE se.supplier_id = %s
            ORDER BY se.entry_date DESC
            LIMIT %s
        """
        return self._execute_query(query, (supplier_id, limit), fetch_all=True) or []