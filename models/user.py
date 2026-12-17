from peewee import Model, CharField, IntegerField
from .db import db

class User(Model):
    user_id = IntegerField()
    name = CharField()
    age = IntegerField()

    class Meta:
        database = db