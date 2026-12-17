
from peewee import Model, AutoField, CharField, IntegerField, BooleanField
from .db import db

class Loan(Model):
    id = AutoField()                       # 貸出記録の管理ID (Integer)
    user_id = CharField()                  # 借りているユーザーのID (Char)
    book_id = IntegerField()               # 貸し出している書籍のID (Integer)
    status = CharField(default='貸出中')    # 貸出状況 (Char)
    loan_period = CharField()              # 貸出期間 (Char)
    returned = BooleanField(default=False) # 返却有無 (Boolean)

    class Meta:
        database = db
