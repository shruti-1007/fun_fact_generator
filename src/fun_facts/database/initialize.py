
from .operations import create_table
from .seed import seed_database


def initialize_database():
    create_table()
    seed_database()
