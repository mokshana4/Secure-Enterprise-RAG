from app.auth.auth import hash_password

users_db = {
    "admin": {
        "username": "admin",
        "password": hash_password("admin123"),
        "role": "Admin",
    },
    "hr": {
        "username": "hr",
        "password": hash_password("hr123"),
        "role": "hr",
    },
    "finance": {
        "username": "finance",
        "password": hash_password("finance123"),
        "role": "finance",
    },
    "employee": {
        "username": "employee",
        "password": hash_password("employee123"),
        "role": "employee",
    },
}