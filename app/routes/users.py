from fastapi import APIRouter
from app.auth import create_token

router = APIRouter(prefix="/users")

fake_users = {
    "admin": {"password": "1234", "id": 1}
}

@router.post("/login")
def login(username: str, password: str):
    if username in fake_users and fake_users[username]["password"] == password:
        token = create_token(fake_users[username]["id"])
        return {"token": token}
    return {"error": "Invalid credentials"}
