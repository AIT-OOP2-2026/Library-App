from peewee import Model, CharField, DecimalField
from .db import db

class Book(Model):
    book_name = CharField()
    jan_code = DecimalField()
    genre = CharField()

    class Meta:
        database = db