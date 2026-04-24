from fastapi import APIRouter
from pydantic import BaseModel
from app.database import insert_user
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from app.auth   import create_token, verify_token
from app.database import create_table, insert_user, findUserByEmail, insertSubcription, getSubscriptions
from app.security import hash_password, verify_password
from app.auth import get_current_user



class UserCreate(BaseModel):
    email: str
    password: str
router = APIRouter(tags=["Auth"])


@router.get("/me")
def me(email: str = Depends(get_current_user)):
    return {'email': email}


@router.post("/register")
def register(user: UserCreate):
    hashed = hash_password(user.password)
    try:
        insert_user(user.email, hashed)

        return {
            "status": "success",
            "message": f"User {user.email} registered successfully",
            "user_email": user.email
        }
    except:
        raise HTTPException(status_code=400, detail="User already exists")

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    find_user = findUserByEmail(form_data.username)

    if not find_user or not verify_password(form_data.password, find_user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    token = create_token({"sub": find_user.email})
    return {"access_token": token, "token_type": "bearer"}