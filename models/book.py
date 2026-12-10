from peewee import Model, CharField, DecimalField
from .db import db

class Book(Model):
    book_name = CharField()
    book_id = DecimalField()
    genre = CharField()

    class Meta:
        database = db