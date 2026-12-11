from .user import user_bp
from .product import product_bp
from .loan_return import loan_return_bp

# Blueprintをリストとしてまとめる
blueprints = [
  user_bp,
  product_bp,
  loan_return_bp
]
