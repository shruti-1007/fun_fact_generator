import sqlite3

def get_connection():
    con = sqlite3.connect("data/fun_facts.db")
    con.execute("PRAGMA foreign_keys = ON")
    return con