from peewee import Model, CharField
from .db import db

class Book(Model):
    book_name = CharField()
    genre = CharField()

    class Meta:
        database = db