from fastapi import APIRouter, HTTPException
from app.config import supabase
from app.schemas import UserAuth

auth_router = APIRouter(prefix="/auth")

# SIGNUP
@auth_router.post("/signup")
def signup(user: UserAuth):
    try:
        # SDK supabase 2.x
        response = supabase.auth.sign_up({
            "email": user.email,
            "password": user.password
        })
        return {"message": "User signed up", "user": response.user}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# LOGIN
@auth_router.post("/login")
def login(user: UserAuth):
    try:
        response = supabase.auth.sign_in_with_password({
            "email": user.email,
            "password": user.password
        })
        return {"message": "Login successful", "session": response}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
