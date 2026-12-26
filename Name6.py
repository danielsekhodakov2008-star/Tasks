import hashlib
import hmac
import os
import sqlite3

DB_NAME = "users.db"
ITERATIONS = 600_000

def create_table(conn):
    with conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                login     TEXT NOT NULL UNIQUE,
                password  TEXT NOT NULL,
                full_name TEXT NOT NULL
            )
        """)

def hash_password(password, salt=None):
    if salt is None:
        salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ITERATIONS)
    return f"{salt.hex()}${digest.hex()}"

def verify_password(password, stored):
    salt = bytes.fromhex(stored.split("$")[0])
    return hmac.compare_digest(hash_password(password, salt), stored)

def add_user(conn, login, password, full_name):
    try:
        with conn:
            conn.execute(
                "INSERT INTO users (login, password, full_name) VALUES (?, ?, ?)",
                (login, hash_password(password), full_name),
            )
        return True
    except sqlite3.IntegrityError:
        return False

def authenticate(conn, login, password):
    row = conn.execute(
        "SELECT password FROM users WHERE login = ?", (login,)
    ).fetchone()
    return row is not None and verify_password(password, row[0])

def update_password(conn, login, old_password, new_password):
    if not authenticate(conn, login, old_password):
        return False
    with conn:
        conn.execute(
            "UPDATE users SET password = ? WHERE login = ?",
            (hash_password(new_password), login),
        )
    return True

def main():
    conn = sqlite3.connect(DB_NAME)
    create_table(conn)

    while True:
        print("\n1 - Додати користувача")
        print("2 - Оновити пароль")
        print("3 - Перевірити автентифікацію")
        print("0 - Вихід")
        choice = input("Ваш вибір: ").strip()

        if choice == "1":
            login = input("Логін: ").strip()
            password = input("Пароль: ")
            full_name = input("ПІБ: ").strip()
            if not (login and password and full_name):
                print("Усі поля обов'язкові.")
            elif add_user(conn, login, password, full_name):
                print("Користувача додано.")
            else:
                print("Такий логін уже існує.")

        elif choice == "2":
            login = input("Логін: ").strip()
            old_password = input("Старий пароль: ")
            new_password = input("Новий пароль: ")
            if not new_password:
                print("Новий пароль не може бути порожнім.")
            elif update_password(conn, login, old_password, new_password):
                print("Пароль оновлено.")
            else:
                print("Невірний логін або пароль.")

        elif choice == "3":
            login = input("Логін: ").strip()
            password = input("Пароль: ")
            if authenticate(conn, login, password):
                print("Автентифікація успішна.")
            else:
                print("Невірний логін або пароль.")

        elif choice == "0":
            break

        else:
            print("Невідома команда.")

    conn.close()

if __name__ == "__main__":
    main()