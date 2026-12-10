from flask import Blueprint, render_template
from models import Loan

# Blueprintの作成
kashidashi_bp = Blueprint('kashidashi-list', __name__, url_prefix='/kashidashi-list')


@kashidashi_bp.route('/')
def list():
    loans = Loan.select()
    return render_template('kashidashi_list.html', title='貸出状況一覧', loans=loans)