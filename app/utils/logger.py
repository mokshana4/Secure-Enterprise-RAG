from app.database.db import conn

def log_action(
    username,
    role,
    action,
    details
):

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO audit_logs
        (
            username,
            role,
            action,
            details
        )
        VALUES (?, ?, ?, ?)
        """,
        (
            username,
            role,
            action,
            details
        )
    )

    conn.commit()

def save_chat(
    username,
    role,
    question,
    answer
):

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO chat_history
        (
            username,
            role,
            question,
            answer
        )
        VALUES (?, ?, ?, ?)
        """,
        (
            username,
            role,
            question,
            answer
        )
    )

    conn.commit()