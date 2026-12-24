
from .user import user_bp
from .book import book_bp
from .loan import kashidashi_bp
from .loan_return import loan_return_bp
from .stats_monthly_loans import stats_monthly_bp 

# Blueprintをリストとしてまとめる
blueprints = [
    user_bp,
    book_bp,
    kashidashi_bp,
    loan_return_bp,
    stats_monthly_bp
]
