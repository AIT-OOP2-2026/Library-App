from flask import Flask, render_template
from peewee import fn
from models import initialize_database, Book, Loan
from routes import blueprints

app = Flask(__name__)

# データベースの初期化
initialize_database()

# 各Blueprintをアプリケーションに登録
for blueprint in blueprints:
    app.register_blueprint(blueprint)

# ホームページのルート
@app.route('/')
def index():
   # Loanテーブルから book_id ごとに貸出回数を集計し、上位5件を取得
    query = (
        Loan
        .select(Book.book_name, fn.COUNT(Loan.id).alias('loan_count'))
        .join(Book, on=(Loan.book_id == Book.id))
        .group_by(Book.id, Book.book_name)
        .order_by(fn.COUNT(Loan.id).desc())
        .limit(5)
    )

    rows = list(query.namedtuples())
    top5_labels = [row.book_name for row in rows]
    top5_counts = [row.loan_count for row in rows]

    # labels と counts を index.html に渡す
    return render_template('index.html', top5_labels=top5_labels, top5_counts=top5_counts)
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
