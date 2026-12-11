from flask import Blueprint, render_template, request, redirect, url_for
from datetime import datetime, timedelta
from models import Loan, User, Product

loan_return_bp = Blueprint('loan_return', __name__, url_prefix='/loan_return')


@loan_return_bp.route('/', methods=['GET', 'POST'])
def manage():
    message = None

    if request.method == 'POST':
        user_id = request.form['user_id']
        book_id = int(request.form['book_id'])
        action = request.form['action']  # 'loan'（貸出）または 'return'（返却）

        if action == 'loan':
            # 貸出期間を自動設定（例：今日 〜 2週間後）
            today = datetime.now()
            due_date = today + timedelta(days=14)
            period_str = f"{today.strftime('%Y/%m/%d')} 〜 {due_date.strftime('%Y/%m/%d')}"

            Loan.create(
                user_id=user_id,
                book_id=book_id,
                status='貸出中',
                loan_period=period_str,
                returned=False
            )
            # 登録後、貸出状況一覧画面へ移動して反映を確認
            return redirect(url_for('loan_return.list'))
    
        elif action == 'return':
            # 該当ユーザー・該当書籍で「未返却」の貸出記録を検索
            target_loan = Loan.get_or_none(
                (Loan.user_id == user_id) &
                (Loan.book_id == book_id) &
                (Loan.returned == False)
            )
            if target_loan:
                target_loan.status = '返却済'
                target_loan.returned = True
                target_loan.save()
                return redirect(url_for('kashidashi-list.list'))
            else:
                message = 'エラー：該当する貸出中の記録が見つかりませんでした。'

    users = User.select()
    products = Product.select()
    active_loans = Loan.select().where(Loan.returned == False)

    return render_template(
        'loan_return.html',
        users=users,
        products=products,
        active_loans=active_loans,
        message=message
    )
