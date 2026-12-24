
from flask import Flask, render_template
from peewee import fn
from models import initialize_database, Book, Loan
from routes import blueprints
from services.statistics_by_age import get_age_genre_data

app = Flask(__name__)

# データベースの初期化
initialize_database()

# 各Blueprintをアプリケーションに登録
for blueprint in blueprints:
    app.register_blueprint(blueprint)


# ホームページのルート
@app.route('/')
def index():
    # 年齢別・ジャンル別の貸出数を集計
    age_genre_data = get_age_genre_data()

    # 本ごとの累計貸出数TOP5を集計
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

    # 集計結果をホーム画面に渡す
    return render_template(
        'index.html',
        age_genre_data=age_genre_data,
        top5_labels=top5_labels,
        top5_counts=top5_counts
    )


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
