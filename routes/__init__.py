"""
Package routes - Gestion des routes Flask
"""
from .auth_routes import AuthRoutes
from .category_routes import CategoryRoutes
from .product_routes import ProductRoutes
from .supplier_routes import SupplierRoutes
from .stock_routes import StockRoutes

__all__ = [
    'AuthRoutes',
    'CategoryRoutes',
    'ProductRoutes',
    'SupplierRoutes',
    'StockRoutes'
]