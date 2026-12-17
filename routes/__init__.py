
from .user import user_bp
from .book import book_bp
from .loan import kashidashi_bp

# Blueprintをリストとしてまとめる
blueprints = [
    user_bp,
    book_bp,
    kashidashi_bp,
]
