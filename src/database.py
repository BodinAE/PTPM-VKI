import sqlite3
from contextlib import closing


class DatabaseRepository:

    def __init__(self, db_path):
        self.db_path = db_path
        self.db_conn = sqlite3.connect(db_path)
        with self.db_conn:
            db_curs = self.db_conn.cursor()
            db_curs.execute("""
                CREATE TABLE IF NOT EXISTS comments (
                    id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL,
                    message TEXT NOT NULL
                )
            """)
            db_curs.close()

    def get_by_id(self, comment_id: int):
        db_curs = self.db_conn.cursor()
        db_curs.execute(
            "SELECT id, name, message FROM comments WHERE id = ?",
            (comment_id,)
        )
        res = db_curs.fetchone()
        db_curs.close()
        return res

    def get_by_name(self, name: str):
        db_curs = self.db_conn.cursor()
        db_curs.execute(
            "SELECT id, name, message FROM comments WHERE name = ?",
            (name,)
        )
        res = db_curs.fetchall()
        db_curs.close()
        return res

    def add_comment(self, comment_id: int, name: str, message: str) -> bool:
        clean_name = name[:256]
        clean_message = message[:8096]
        try:
            with self.db_conn:
                with closing(self.db_conn.cursor()) as db_curs:
                    db_curs.execute(
                        "INSERT INTO comments (id, name, message) VALUES (?, ?, ?)",
                        (comment_id, clean_name, clean_message)
                    )
            return True
        except sqlite3.Error:
            return False

    def update(self, comment_id: int, new_message: str) -> bool:
        clean_message = new_message[:8096]
        try:
            with self.db_conn:
                with closing(self.db_conn.cursor()) as db_curs:
                    db_curs.execute(
                        "UPDATE comments SET message = ? WHERE id = ?",
                        (clean_message, comment_id)
                    )
                    return db_curs.rowcount > 0
        except sqlite3.Error:
            return False

    def delete(self, comment_id: int) -> bool:
        try:
            with self.db_conn:
                with closing(self.db_conn.cursor()) as db_curs:
                    db_curs.execute(
                        "DELETE FROM comments WHERE id = ?",
                        (comment_id,)
                    )
                    return db_curs.rowcount > 0
        except sqlite3.Error:
            return False