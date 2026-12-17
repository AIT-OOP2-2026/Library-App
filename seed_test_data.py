from models import initialize_database, Loan

initialize_database()

# 過去の月のテストデータをまとめて追加
test_loans = [
    ("1", 1, "2026/08/10 〜 2026/08/24"),
    ("1", 1, "2026/09/05 〜 2026/09/19"),
    ("1", 1, "2026/09/20 〜 2026/10/04"),
    ("1", 1, "2026/11/01 〜 2026/11/15"),
    ("1", 1, "2026/11/12 〜 2026/11/26"),
    ("1", 1, "2026/11/25 〜 2026/12/09"),
]

for user_id, book_id, period in test_loans:
    Loan.create(
        user_id=user_id,
        book_id=book_id,
        status='返却済',
        loan_period=period,
        returned=True
    )

print("テストデータを追加しました")
