"""
Script pour créer un utilisateur administrateur
Version POO
"""
import bcrypt
import mysql.connector
from dotenv import load_dotenv
import os
import sys


class AdminCreator:
    """Classe pour créer un utilisateur administrateur"""
    
    def __init__(self):
        """Initialise la connexion à la base de données"""
        load_dotenv()
        
        try:
            self.db = mysql.connector.connect(
                host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
                database=os.getenv('DB_NAME', 'gestion_stock')
            )
            self.cursor = self.db.cursor()
            print("✅ Connexion à la base de données réussie")
        except mysql.connector.Error as e:
            print(f"❌ Erreur de connexion à la base de données: {e}")
            sys.exit(1)
    
    @staticmethod
    def hash_password(password):
        """Hasher un mot de passe"""
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
    
    def user_exists(self, username):
        """Vérifie si un utilisateur existe déjà"""
        self.cursor.execute("SELECT id FROM users WHERE username = %s", (username,))
        return self.cursor.fetchone() is not None
    
    def create_admin(self, username='admin', password='admin123', role='admin'):
        """
        Crée un utilisateur administrateur
        
        Args:
            username: Nom d'utilisateur (défaut: admin)
            password: Mot de passe (défaut: admin123)
            role: Rôle (défaut: admin)
        """
        try:
            # Vérifier si l'utilisateur existe déjà
            if self.user_exists(username):
                print(f"⚠️  L'utilisateur '{username}' existe déjà")
                response = input("Voulez-vous le supprimer et le recréer? (o/n): ")
                if response.lower() == 'o':
                    self.cursor.execute("DELETE FROM users WHERE username = %s", (username,))
                    self.db.commit()
                    print(f"✅ Utilisateur '{username}' supprimé")
                else:
                    print("❌ Opération annulée")
                    return
            
            # Hasher le mot de passe
            hashed_password = self.hash_password(password)
            
            # Insérer l'utilisateur
            self.cursor.execute(
                "INSERT INTO users (username, password, role) VALUES (%s, %s, %s)",
                (username, hashed_password, role)
            )
            self.db.commit()
            
            print("\n" + "=" * 60)
            print("✅ Utilisateur administrateur créé avec succès!")
            print("=" * 60)
            print(f"👤 Username: {username}")
            print(f"🔑 Password: {password}")
            print(f"👑 Role: {role}")
            print("=" * 60)
            print("\n⚠️  IMPORTANT: Changez ce mot de passe après la première connexion!")
            
        except mysql.connector.Error as e:
            self.db.rollback()
            print(f"❌ Erreur lors de la création de l'utilisateur: {e}")
    
    def close(self):
        """Ferme la connexion à la base de données"""
        if self.cursor:
            self.cursor.close()
        if self.db:
            self.db.close()
        print("\n✅ Connexion fermée")


def main():
    """Fonction principale"""
    print("\n" + "=" * 60)
    print("🔧 Création d'un utilisateur administrateur")
    print("=" * 60 + "\n")
    
    creator = AdminCreator()
    
    try:
        # Utiliser les valeurs par défaut ou demander à l'utilisateur
        use_default = input("Utiliser les identifiants par défaut (admin/admin123)? (o/n): ")
        
        if use_default.lower() == 'o':
            creator.create_admin()
        else:
            username = input("Nom d'utilisateur: ")
            password = input("Mot de passe: ")
            role = input("Rôle (admin/employee) [admin]: ") or 'admin'
            
            creator.create_admin(username, password, role)
    
    finally:
        creator.close()


if __name__ == '__main__':
    main()