from .user import user_bp
from .product import product_bp
from .loan import kashidashi_bp

# Blueprintをリストとしてまとめる
blueprints = [
    user_bp,
    product_bp,
    kashidashi_bp,
]
