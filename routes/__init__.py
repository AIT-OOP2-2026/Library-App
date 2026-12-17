
from .user import user_bp
from .book import book_bp
from .loan import kashidashi_bp
from .loan_return import loan_return_bp

# Blueprintをリストとしてまとめる
blueprints = [
    user_bp,
    book_bp,
    kashidashi_bp,
    loan_return_bp,
]
