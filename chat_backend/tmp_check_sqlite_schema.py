import sqlite3


def main():
    conn = sqlite3.connect(r"e:\biye\chat\chat_backend\db.sqlite3")
    cur = conn.cursor()
    rows = cur.execute(
        """
        SELECT name, sql
        FROM sqlite_master
        WHERE type = 'table' AND name NOT LIKE 'sqlite_%'
        ORDER BY name
        """
    ).fetchall()

    for name, sql in rows:
        print(f"TABLE: {name}")
        print(sql or "")
        print()


if __name__ == "__main__":
    main()
