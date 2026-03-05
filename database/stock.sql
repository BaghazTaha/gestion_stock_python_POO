-- Création de la base de données
CREATE DATABASE IF NOT EXISTS gestion_stock CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE gestion_stock;

-- 📦 1. Table categories
CREATE TABLE categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 🧾 2. Table products
CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category_id INT,
    name VARCHAR(150) NOT NULL,
    reference VARCHAR(100) UNIQUE,
    description TEXT,
    price DECIMAL(10,2) NOT NULL,
    quantity INT NOT NULL DEFAULT 0,
    min_quantity INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE SET NULL
);

-- 🏢 3. Table suppliers
CREATE TABLE suppliers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    phone VARCHAR(20),
    email VARCHAR(150),
    address TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 📥 4. Table stock_entries (Entrées de stock)
CREATE TABLE stock_entries (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT NOT NULL,
    supplier_id INT,
    quantity INT NOT NULL,
    entry_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE,
    FOREIGN KEY (supplier_id) REFERENCES suppliers(id) ON DELETE SET NULL
);

-- 📤 5. Table stock_exits (Sorties de stock)
CREATE TABLE stock_exits (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    reason VARCHAR(100),
    exit_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
);

-- 👤 6. Table users
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role ENUM('admin','employee') DEFAULT 'employee',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 📊 7. Table stock_movements (Historique complet)
CREATE TABLE stock_movements (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT NOT NULL,
    type ENUM('IN','OUT') NOT NULL,
    quantity INT NOT NULL,
    movement_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
);

-- Insertion de données de test
-- Catégories
INSERT INTO categories (name, description) VALUES 
('Électronique', 'Produits électroniques et accessoires'),
('Alimentaire', 'Produits alimentaires'),
('Vêtements', 'Articles vestimentaires');



-- Fournisseurs
INSERT INTO suppliers (name, phone, email, address) VALUES 
('TechSupply Co', '0123456789', 'contact@techsupply.com', '123 Rue Tech, Paris'),
('AlimFresh', '0987654321', 'info@alimfresh.com', '456 Avenue Fresh, Lyon');

-- Produits
INSERT INTO products (category_id, name, reference, description, price, quantity, min_quantity) VALUES 
(1, 'Souris sans fil', 'REF-SOURIS-001', 'Souris ergonomique sans fil', 25.99, 50, 10),
(1, 'Clavier mécanique', 'REF-CLAVIER-001', 'Clavier gaming RGB', 89.99, 30, 5),
(2, 'Café en grains 1kg', 'REF-CAFE-001', 'Café arabica premium', 15.50, 100, 20);