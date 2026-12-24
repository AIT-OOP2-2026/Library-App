from peewee import fn

from models.user import User
from models.book import Book
from models.loan import Loan


# 年齢層
AGE_GROUPS = [
    "10歳未満",
    "10代",
    "20代",
    "30代",
    "40代",
    "50代",
    "60代以上"
]

# 固定ジャンル
# 書籍登録画面で使用しているジャンル名に合わせて変更する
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


def get_age_group(age):
    """年齢から年齢層を判定する"""
    if age < 10:
        return "10歳未満"
    elif age < 60:
        return f"{age // 10 * 10}代"
    else:
        return "60代以上"


def get_age_genre_data():
    """年齢層別・ジャンル別の貸出数を集計する"""

    # 年齢層とジャンルの組み合わせごとの貸出数
    counts = {
        age_group: {genre: 0 for genre in GENRES}
        for age_group in AGE_GROUPS
    }

    # LoanをUserとBookに結合して集計
    query = (
        Loan
        .select(
            User.age,
            Book.genre,
            fn.COUNT(Loan.id).alias("loan_count")
        )
        .join(User, on=(Loan.user_id == User.user_id))
        .switch(Loan)
        .join(Book, on=(Loan.book_id == Book.id))
        .group_by(User.age, Book.genre)
    )

    for record in query:
        age_group = get_age_group(record.user.age)
        genre = record.book.genre

        if genre in GENRES:
            counts[age_group][genre] += record.loan_count

    # Chart.js用のデータに変換
    datasets = []
    
    for age_group in AGE_GROUPS:
        datasets.append({
            "label": age_group,
            "data": [
                counts[age_group][genre]
                for genre in GENRES
            ]
        })

    return {
        "labels": GENRES,
        "datasets": datasets
    }