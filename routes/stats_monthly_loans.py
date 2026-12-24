from collections import Counter
from datetime import datetime
from flask import Blueprint, jsonify
from models import Loan

stats_monthly_bp = Blueprint(
    'stats_monthly',
    __name__,
    url_prefix='/api/stats'
)

@stats_monthly_bp.route('/monthly-loans')
def get_monthly_loans():
    # TODO 1: 直近6ヶ月（または12ヶ月）の "YYYY/MM" リスト（labels）を作る
    labels = []   # 初期化
    now = datetime.now()
    total = now.year * 12 + (now.month - 1)
    for offset in range(-5, 1):
        year = (total + offset) // 12
        month = (total + offset) % 12 + 1
        labels.append(f"{year}/{month:02d}")

    # TODO 2: Loan.select() で全件取得し、loan_period の先頭7文字を Counter で数える

    counts = Counter()
    for loan in Loan.select():
        if loan.loan_period and len(loan.loan_period) >= 7:
            loan_period = loan.loan_period[:7]  # "YYYY/MM" の形式に変換
            counts[loan_period] += 1

    # TODO 3: labels の順に counts から件数を取り出して data リストを作る（無ければ 0）
    data = [counts.get(label,0)for label in labels]

    return jsonify({
        'labels': labels,
        'data': data
    })
