"""
Modèle pour gérer les mouvements de stock
"""
from .base import BaseModel


class StockModel(BaseModel):
    """Modèle pour gérer les mouvements de stock"""
    
    def add_entry(self, product_id, supplier_id, quantity):
        """Ajouter une entrée de stock"""
        cursor = self.mysql.connection.cursor()
        try:
            # Insérer l'entrée
            cursor.execute(
                "INSERT INTO stock_entries (product_id, supplier_id, quantity) VALUES (%s, %s, %s)",
                (product_id, supplier_id, quantity)
            )
            
            # Mettre à jour la quantité du produit
            cursor.execute(
                "UPDATE products SET quantity = quantity + %s WHERE id = %s",
                (quantity, product_id)
            )
            
            # Enregistrer le mouvement
            cursor.execute(
                "INSERT INTO stock_movements (product_id, type, quantity) VALUES (%s, 'IN', %s)",
                (product_id, quantity)
            )
            
            self.mysql.connection.commit()
            entry_id = cursor.lastrowid
            cursor.close()
            return entry_id
        except Exception as e:
            self.mysql.connection.rollback()
            cursor.close()
            raise e
    
    def add_exit(self, product_id, quantity, reason=None):
        """Ajouter une sortie de stock"""
        cursor = self.mysql.connection.cursor()
        try:
            # Vérifier si le stock est suffisant
            cursor.execute("SELECT quantity FROM products WHERE id = %s", (product_id,))
            product = cursor.fetchone()
            
            if not product or product['quantity'] < quantity:
                raise ValueError("Stock insuffisant pour cette sortie")
            
            # Insérer la sortie
            cursor.execute(
                "INSERT INTO stock_exits (product_id, quantity, reason) VALUES (%s, %s, %s)",
                (product_id, quantity, reason)
            )
            
            # Mettre à jour la quantité du produit
            cursor.execute(
                "UPDATE products SET quantity = quantity - %s WHERE id = %s",
                (quantity, product_id)
            )
            
            # Enregistrer le mouvement
            cursor.execute(
                "INSERT INTO stock_movements (product_id, type, quantity) VALUES (%s, 'OUT', %s)",
                (product_id, quantity)
            )
            
            self.mysql.connection.commit()
            exit_id = cursor.lastrowid
            cursor.close()
            return exit_id
        except Exception as e:
            self.mysql.connection.rollback()
            cursor.close()
            raise e
    
    def get_all_entries(self, limit=100):
        """Récupérer toutes les entrées de stock"""
        query = """
            SELECT se.*, p.name as product_name, s.name as supplier_name
            FROM stock_entries se
            JOIN products p ON se.product_id = p.id
            LEFT JOIN suppliers s ON se.supplier_id = s.id
            ORDER BY se.entry_date DESC
            LIMIT %s
        """
        return self._execute_query(query, (limit,), fetch_all=True) or []
    
    def get_all_exits(self, limit=100):
        """Récupérer toutes les sorties de stock"""
        query = """
            SELECT se.*, p.name as product_name
            FROM stock_exits se
            JOIN products p ON se.product_id = p.id
            ORDER BY se.exit_date DESC
            LIMIT %s
        """
        return self._execute_query(query, (limit,), fetch_all=True) or []
    
    def get_movements(self, limit=100):
        """Récupérer tous les mouvements de stock"""
        query = """
            SELECT sm.*, p.name as product_name, p.reference
            FROM stock_movements sm
            JOIN products p ON sm.product_id = p.id
            ORDER BY sm.movement_date DESC
            LIMIT %s
        """
        return self._execute_query(query, (limit,), fetch_all=True) or []
    
    def get_product_history(self, product_id):
        """Récupérer l'historique d'un produit"""
        query = """
            SELECT * FROM stock_movements 
            WHERE product_id = %s 
            ORDER BY movement_date DESC
        """
        return self._execute_query(query, (product_id,), fetch_all=True) or []
    
    def get_statistics(self):
        """Récupérer les statistiques de stock"""
        cursor = self.mysql.connection.cursor()
        
        stats = {}
        
        # Total des produits
        cursor.execute("SELECT COUNT(*) as total FROM products")
        stats['total_products'] = cursor.fetchone()['total']
        
        # Valeur totale du stock
        cursor.execute("SELECT SUM(price * quantity) as total_value FROM products")
        stats['total_value'] = cursor.fetchone()['total_value'] or 0
        
        # Nombre total d'unités en stock
        cursor.execute("SELECT SUM(quantity) as total_units FROM products")
        stats['total_units'] = cursor.fetchone()['total_units'] or 0
        
        # Stock par catégorie
        cursor.execute("""
            SELECT c.name, COUNT(p.id) as product_count, SUM(p.quantity) as total_quantity
            FROM categories c
            LEFT JOIN products p ON c.id = p.category_id
            GROUP BY c.id, c.name
            ORDER BY total_quantity DESC
        """)
        stats['stock_by_category'] = cursor.fetchall()
        
        # Dernières entrées
        cursor.execute("""
            SELECT se.*, p.name as product_name
            FROM stock_entries se
            JOIN products p ON se.product_id = p.id
            ORDER BY se.entry_date DESC
            LIMIT 10
        """)
        stats['recent_entries'] = cursor.fetchall()
        
        # Dernières sorties
        cursor.execute("""
            SELECT se.*, p.name as product_name
            FROM stock_exits se
            JOIN products p ON se.product_id = p.id
            ORDER BY se.exit_date DESC
            LIMIT 10
        """)
        stats['recent_exits'] = cursor.fetchall()
        
        cursor.close()
        return stats