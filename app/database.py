from sqlalchemy import create_engine, text
from app.security import hash_password
import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./subscriptions.db")

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

def create_table():
    with engine.connect() as conn:
        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,   
        email TEXT unique not null,
        password TEXT not null
        )
        """))

        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS subscriptions (
        id INTEGER PRIMARY KEY,
        name TEXT,
        price INTEGER,
        user_email TEXT
                          )
                          """))
        conn.commit()

def insert_user(email: str, password: str):
    with engine.connect() as conn:
        conn.execute(text("""
        INSERT INTO users (email, password)
        VALUES (:email, :password)
        """), {
            'email': email,
            'password': password
        })
        conn.commit()


def findUserByEmail(email: str):
    with engine.connect() as conn:
        result = conn.execute(text("""
        SELECT * FROM users WHERE email = :email
        """), {
            'email': email
        })
        return result.fetchone()

def insertSubcription(name: str, email: str, price: int):
    with engine.connect() as conn:
        conn.execute(text("""
                          INSERT INTO subscriptions (name, price, user_email)
                          VALUES (:name, :price, :email)
                          """), {
                         "name": name,
                         "price": price,
                         "email": email
                     })
        conn.commit()


def getSubscriptions(email: str):
    with engine.connect() as conn:
        result = conn.execute(text("""
                                   SELECT name, price
                                   FROM subscriptions
                                   WHERE user_email = :email
                                   """), {"email": email})

        rows = result.fetchall()

        return rows


def deleteSubcription(name: str, email: str):
    with engine.connect() as conn:
        result = conn.execute(text("""
                          DELETE FROM subscriptions
                          WHERE name = :name AND user_email = :email
                          """), {
                         "name": name,
                         "email": email
                     })
        conn.commit()
        return result

def update_subscription(old_name: str, new_name: str, new_price: int, email: str):
    with engine.connect() as conn:
        result = conn.execute(text("""
            UPDATE subscriptions 
            SET name = :new_name, price = :new_price
            WHERE name = :old_name AND user_email = :email
        """), {
            "new_name": new_name,
            "new_price": new_price,
            "old_name": old_name,
            "email": email
        })
        conn.commit()
        return result