"""
Modèle de base abstrait pour tous les modèles
"""
from abc import ABC, abstractmethod


class BaseModel(ABC):
    """Classe de base abstraite pour tous les modèles"""
    
    def __init__(self, mysql):
        """
        Initialise le modèle avec la connexion MySQL
        
        Args:
            mysql: Instance Flask-MySQL
        """
        self.mysql = mysql
    
    def _execute_query(self, query, params=None, fetch_one=False, fetch_all=False, commit=False):
        """
        Méthode utilitaire pour exécuter des requêtes SQL
        
        Args:
            query: Requête SQL à exécuter
            params: Paramètres de la requête
            fetch_one: Récupérer une seule ligne
            fetch_all: Récupérer toutes les lignes
            commit: Effectuer un commit
            
        Returns:
            Résultat de la requête ou ID du dernier insert
        """
        cursor = self.mysql.connection.cursor()
        try:
            cursor.execute(query, params or ())
            
            if commit:
                self.mysql.connection.commit()
                result = cursor.lastrowid
            elif fetch_one:
                result = cursor.fetchone()
            elif fetch_all:
                result = cursor.fetchall()
            else:
                result = None
            
            cursor.close()
            return result
        except Exception as e:
            if commit:
                self.mysql.connection.rollback()
            cursor.close()
            raise e