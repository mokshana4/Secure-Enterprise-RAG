from fastapi import APIRouter

from app.database.db import conn

router = APIRouter()


@router.get("/history")
def get_history():

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM chat_history
        ORDER BY id DESC
        """
    )

    rows = cursor.fetchall()

    return {
        "history": rows
    }