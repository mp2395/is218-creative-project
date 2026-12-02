"""Function alternative used by the repository comparison test."""


def simple_get_owned(connection, record_id, user_id):
    return connection.execute(
        'SELECT * FROM study_sessions WHERE id = ? AND user_id = ?',
        (record_id, user_id),
    ).fetchone()
