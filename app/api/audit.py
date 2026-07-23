from fastapi import APIRouter, Depends

from app.database.db import conn
from app.auth.dependencies import get_current_user

router = APIRouter()


@router.get("/audit")
def get_audit_logs(
    user: dict = Depends(get_current_user)
):

    if user["role"] != "Admin":

        return {
            "error":
            "Only Admin can view audit logs"
        }

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM audit_logs
        ORDER BY timestamp DESC
    """)

    logs = cursor.fetchall()

    return {
        "logs": logs
    }