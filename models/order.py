from peewee import Model, ForeignKeyField, DateTimeField
from .db import db
from .user import User
from .book import Book

class Order(Model):
    user = ForeignKeyField(User, backref='orders')
    product = ForeignKeyField(Book, backref='orders')
    order_date = DateTimeField()

    class Meta:
        database = db
