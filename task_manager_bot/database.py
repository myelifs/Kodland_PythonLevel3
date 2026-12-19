"""SQLite veritabanı katmanı - Discord'dan bağımsız, test edilebilir."""
import sqlite3
from typing import List, Optional, Tuple

Task = Tuple[int, str, bool]


class TaskDatabase:
    def __init__(self, db_path: str = "tasks.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self._create_table()

    def _create_table(self) -> None:
        with self.conn:
            self.conn.execute(
                """CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    description TEXT NOT NULL,
                    completed INTEGER NOT NULL DEFAULT 0
                )"""
            )

    def add_task(self, description: str) -> int:
        if not description or not description.strip():
            raise ValueError("Görev açıklaması boş olamaz.")
        with self.conn:
            cur = self.conn.execute(
                "INSERT INTO tasks (description) VALUES (?)", (description.strip(),)
            )
        return cur.lastrowid

    def delete_task(self, task_id: int) -> bool:
        with self.conn:
            cur = self.conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        return cur.rowcount > 0

    def get_tasks(self) -> List[Task]:
        rows = self.conn.execute(
            "SELECT id, description, completed FROM tasks ORDER BY id"
        ).fetchall()
        return [(r[0], r[1], bool(r[2])) for r in rows]

    def get_task(self, task_id: int) -> Optional[Task]:
        r = self.conn.execute(
            "SELECT id, description, completed FROM tasks WHERE id = ?", (task_id,)
        ).fetchone()
        return (r[0], r[1], bool(r[2])) if r else None

    def complete_task(self, task_id: int) -> bool:
        with self.conn:
            cur = self.conn.execute(
                "UPDATE tasks SET completed = 1 WHERE id = ?", (task_id,)
            )
        return cur.rowcount > 0

    def close(self) -> None:
        self.conn.close()
