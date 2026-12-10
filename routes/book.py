from flask import Blueprint, render_template, request, redirect, url_for
from models import Book

# Blueprintの作成
book_bp = Blueprint('book', __name__, url_prefix='/books')


@book_bp.route('/')
def list():
    books = Book.select()
    return render_template('book_list.html', title='書籍一覧', items=books)


@book_bp.route('/add', methods=['GET', 'POST'])
def add():
    
    # POSTで送られてきたデータは登録
    if request.method == 'POST':
        name = request.form['name']
        jan_code = request.form['jan_code']
        genre = request.form['genre']
        Book.create(book_name=name, jan_code=jan_code, genre=genre)
        return redirect(url_for('book.list'))
    
    return render_template('book_add.html')


@book_bp.route('/edit/<int:jan_code>', methods=['GET', 'POST'])
def edit(jan_code):
    book = Book.get_or_none(Book.jan_code == jan_code)
    if not book:
        return redirect(url_for('book.list'))

    if request.method == 'POST':
        book.book_name = request.form['name']
        book.jan_code = request.form['jan_code']
        book.genre = request.form['genre']
        book.save()
        return redirect(url_for('book.list'))

    return render_template('book_edit.html', book=book)