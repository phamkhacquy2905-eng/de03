import html
import os
import sqlite3
import tempfile
import time
from flask import Flask, redirect, request

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "").strip()
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "123456")
DB_NAME = os.getenv("DB_NAME", "de03_db")
SQLITE_PATH = os.getenv(
    "SQLITE_PATH", os.path.join(tempfile.gettempdir(), "de03_users.db")
)

SEED_USERS = [
    "Phạm Khắc Quy - DH52301662",
    "Nguyễn Văn A",
    "Trần Thị B",
]


def use_mysql():
    return bool(DB_HOST)


def get_connection():
    if use_mysql():
        import pymysql
        from pymysql.cursors import DictCursor

        last_err = None
        for _ in range(15):
            try:
                return pymysql.connect(
                    host=DB_HOST,
                    user=DB_USER,
                    password=DB_PASSWORD,
                    database=DB_NAME,
                    charset="utf8mb4",
                    cursorclass=DictCursor,
                )
            except Exception as err:
                last_err = err
                time.sleep(2)
        raise last_err

    conn = sqlite3.connect(SQLITE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    try:
        if use_mysql():
            with conn.cursor() as cur:
                cur.execute(
                    "CREATE TABLE IF NOT EXISTS `user` ("
                    "id INT AUTO_INCREMENT PRIMARY KEY, "
                    "name VARCHAR(100) NOT NULL"
                    ") ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci"
                )
                cur.execute("SELECT COUNT(*) AS cnt FROM `user`")
                if cur.fetchone()["cnt"] == 0:
                    for name in SEED_USERS:
                        cur.execute("INSERT INTO `user` (name) VALUES (%s)", (name,))
            conn.commit()
        else:
            cur = conn.cursor()
            cur.execute(
                'CREATE TABLE IF NOT EXISTS "user" ('
                "id INTEGER PRIMARY KEY AUTOINCREMENT, "
                "name TEXT NOT NULL"
                ")"
            )
            cur.execute('SELECT COUNT(*) FROM "user"')
            if cur.fetchone()[0] == 0:
                for name in SEED_USERS:
                    cur.execute('INSERT INTO "user" (name) VALUES (?)', (name,))
            conn.commit()
    finally:
        conn.close()


@app.route("/")
def index():
    try:
        init_db()
        conn = get_connection()
        try:
            if use_mysql():
                with conn.cursor() as cur:
                    cur.execute("SELECT id, name FROM `user` ORDER BY id")
                    users = cur.fetchall()
                db_label = f"MySQL 8 ({DB_NAME})"
            else:
                cur = conn.cursor()
                cur.execute('SELECT id, name FROM "user" ORDER BY id')
                users = cur.fetchall()
                db_label = "SQLite (cloud/standalone)"
        finally:
            conn.close()

        rows = "".join(
            f"<tr><td>{u['id']}</td><td>{html.escape(str(u['name']))}</td></tr>"
            for u in users
        )
        return (
            "<!doctype html>"
            "<html lang='vi'><head><meta charset='utf-8'>"
            "<title>De 04 - Repo de03 - User Manager</title>"
            "<style>"
            "body{font-family:Arial,sans-serif;margin:32px;}"
            "table{border-collapse:collapse;min-width:380px;margin-top:12px;}"
            "th,td{border:1px solid #ccc;padding:8px 12px;text-align:left;}"
            "th{background:#f2f2f2;}"
            "</style></head><body>"
            "<h1>Quan ly User (Table: user) - Xin chào</h1>"
            "<p>Sinh vien: Pham Khac Quy - DH52301662</p>"
            f"<p style='color:green'>Ket noi database thanh cong: {html.escape(db_label)}</p>"
            "<form method='post' action='/add' style='margin:12px 0;'>"
            "<input type='text' name='name' placeholder='Nhap ten user moi' required "
            "style='padding:6px 10px;width:240px;'> "
            "<button type='submit' style='padding:6px 14px;'>Them user</button>"
            "</form>"
            "<table><thead><tr><th>ID</th><th>Name</th></tr></thead>"
            f"<tbody>{rows}</tbody></table>"
            "</body></html>"
        )
    except Exception as exc:
        return f"<p style='color:red'>Loi ket noi DB: {html.escape(str(exc))}</p>", 500


@app.route("/add", methods=["POST"])
def add_user():
    name = request.form.get("name", "").strip()
    if name:
        init_db()
        conn = get_connection()
        try:
            if use_mysql():
                with conn.cursor() as cur:
                    cur.execute("INSERT INTO `user` (name) VALUES (%s)", (name,))
                conn.commit()
            else:
                cur = conn.cursor()
                cur.execute('INSERT INTO "user" (name) VALUES (?)', (name,))
                conn.commit()
        finally:
            conn.close()
    return redirect("/")


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)