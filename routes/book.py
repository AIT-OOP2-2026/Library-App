
from flask import Blueprint, render_template, request, redirect, url_for
from models import Book, Loan

# Blueprintの作成
book_bp = Blueprint('book', __name__, url_prefix='/books')

# あらかじめ用意するカテゴリ（ジャンル）
GENRES = [
    '文学・小説',
    'ビジネス・経済',
    '技術・コンピュータ',
    '人文・思想',
    '歴史・地理',
    '芸術・エンタメ',
    '実用・暮らし',
    'その他',
]


@book_bp.route('/')
def list():
    books = Book.select()
    return render_template('book_list.html', title='書籍一覧', items=books)


@book_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        genre = request.form['genre']

        if genre not in GENRES:
            return redirect(url_for('book.add'))

        Book.create(book_name=name, genre=genre)
        return redirect(url_for('book.list'))

    return render_template('book_add.html', genres=GENRES)


@book_bp.route('/edit/<int:book_id>', methods=['GET', 'POST'])
def edit(book_id):
    book = Book.get_or_none(Book.id == book_id)

    if not book:
        return redirect(url_for('book.list'))

    if request.method == 'POST':
        genre = request.form['genre']

        if genre not in GENRES:
            return redirect(url_for('book.edit', book_id=book_id))

        book.book_name = request.form['name']
        book.genre = genre
        book.save()

        return redirect(url_for('book.list'))

    return render_template('book_edit.html', book=book, genres=GENRES)


@book_bp.route('/delete/<int:book_id>', methods=['POST'])
def delete(book_id):
    book = Book.get_or_none(Book.id == book_id)

    if not book:
        return redirect(url_for('book.list'))

    # 貸出履歴のある書籍は削除しない
    has_history = Loan.select().where(
        Loan.book_id == book_id
    ).exists()

    if has_history:
        return "貸出履歴がある書籍は削除できません。", 409

    # 貸出履歴がない場合のみ削除
    book.delete_instance()

    return redirect(url_for('book.list'))
