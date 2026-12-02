"""Small repository boundary; all record reads include the authenticated owner."""
import sqlite3
from flask import current_app, g


def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(current_app.config['DATABASE'])
        g.db.row_factory = sqlite3.Row
        g.db.execute('PRAGMA foreign_keys = ON')
    return g.db


def close_db(error=None):
    db = g.pop('db', None)
    if db is not None:
        db.close()


def initialize():
    db = get_db()
    db.executescript('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        username TEXT NOT NULL UNIQUE,
        display_name TEXT NOT NULL,
        password_hash TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS study_sessions (
        id INTEGER PRIMARY KEY,
        user_id INTEGER NOT NULL REFERENCES users(id),
        subject TEXT NOT NULL,
        session_date TEXT NOT NULL,
        duration_minutes INTEGER NOT NULL CHECK(duration_minutes BETWEEN 1 AND 1440),
        note TEXT NOT NULL DEFAULT '',
        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
    );
    ''')
    with db:
        db.execute('BEGIN IMMEDIATE')
        columns = {row['name'] for row in db.execute('PRAGMA table_info(study_sessions)')}
        if 'submission_id' not in columns:
            db.execute('ALTER TABLE study_sessions ADD COLUMN submission_id TEXT')
        db.execute('''CREATE UNIQUE INDEX IF NOT EXISTS unique_study_submission
            ON study_sessions (user_id, submission_id)''')


class StudyRepository:
    def __init__(self, connection):
        self.db = connection

    def add(self, user_id, values, submission_id=None):
        with self.db:
            cursor = self.db.execute('''INSERT INTO study_sessions
                (user_id, subject, session_date, duration_minutes, note, submission_id)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(user_id, submission_id) DO NOTHING''',
                (user_id, *values, submission_id))
            if cursor.rowcount:
                return cursor.lastrowid
            row = self.db.execute('''SELECT id FROM study_sessions
                WHERE user_id = ? AND submission_id = ?''', (user_id, submission_id)).fetchone()
            return row['id']

    def recent(self, user_id):
        return self.db.execute('''SELECT * FROM study_sessions WHERE user_id = ?
            ORDER BY session_date DESC, id DESC''', (user_id,)).fetchall()

    def get_owned(self, record_id, user_id):
        return self.db.execute('SELECT * FROM study_sessions WHERE id = ? AND user_id = ?',
                               (record_id, user_id)).fetchone()
