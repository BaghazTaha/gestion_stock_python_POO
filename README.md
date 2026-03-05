# 📦 Système de Gestion de Stock

Application web de gestion de stock développée avec python (POO) et MySQL, utilisant une architecture orientée objet.

## 🚀 Installation

### 1. Cloner le projet
```bash
git clone <votre-repo>
cd gestion_stock
```

### 2. Créer un environnement virtuel
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 4. Configurer la base de données
```bash
# Créer la base de données MySQL
mysql -u root -p < database/stock.sql
```

### 5. Configurer les variables d'environnement

Créez un fichier `.env` à la racine :
```env
SECRET_KEY=votre-cle-secrete
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=votre_mot_de_passe
DB_NAME=gestion_stock
```

### 6. Créer un utilisateur administrateur
```bash
python create_admin.py
```

### 7. Lancer l'application
```bash
# Méthode 1
python app.py

# Méthode 2
python run.py

# Méthode 3
flask run
```

## 📁 Structure du Projet
```
gestion_stock/
├── models/              # Modèles (POO)
│   ├── __init__.py
│   ├── base.py
│   ├── category.py
│   ├── product.py
│   ├── supplier.py
│   ├── stock.py
│   └── user.py
├── routes/              # Routes (POO)
│   ├── __init__.py
│   ├── base_routes.py
│   ├── auth_routes.py
│   ├── category_routes.py
│   ├── product_routes.py
│   ├── supplier_routes.py
│   └── stock_routes.py
├── templates/           # Templates HTML
├── static/              # Fichiers statiques (CSS, JS)
├── database/            # Scripts SQL
├── app.py               # Application principale
├── config.py            # Configuration
├── create_admin.py      # Script création admin
├── run.py               # Script de lancement
├── requirements.txt     # Dépendances
└── .env                 # Variables d'environnement
```

## 👤 Identifiants par défaut

- **Username:** admin
- **Password:** admin123

⚠️ **Changez ces identifiants après la première connexion!**

## 📝 Fonctionnalités

✅ Gestion des produits
✅ Gestion des catégories
✅ Gestion des fournisseurs
✅ Entrées/Sorties de stock
✅ Alertes stock faible
✅ Rapports et statistiques
✅ Authentification utilisateurs
✅ Gestion des rôles (Admin/Employé)

## 🛠️ Technologies

- Python 3.8+
- Flask 3.0
- MySQL
- HTML/CSS/JavaScript
- Bootstrap (via CDN)

## 📄 Licence

MIT License
