from fastapi import FastAPI
from app.database import create_table
from fastapi.security import OAuth2PasswordBearer
from app.routes import auth, subscriptions



oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")
app = FastAPI(title="My FastAPI")

app.include_router(auth.router)
app.include_router(subscriptions.router)



@app.get("/")
def root():
    return {"status": "ok", "service": "subscription-tracker-api"}

@app.on_event("startup")
def startup():
    create_table()


