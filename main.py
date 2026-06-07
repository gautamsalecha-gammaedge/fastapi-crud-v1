from fastapi import FastAPI
from database import SessionLocal
from models import UserDB
from schemas import UserCreate , UserUpdate

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "FastAPI + PostgreSQL"}


@app.post("/users", status_code=201)
def create_user(user: UserCreate):

    db = SessionLocal()

    db_user = UserDB(
        name=user.name,
        age=user.age,
        city=user.city
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    db.close()

    return db_user

@app.get("/users")
def get_users():

    db = SessionLocal()

    users = db.query(UserDB).all()

    db.close()

    return users

@app.get("/users/{id}")
def get_user(id: int):

    db = SessionLocal()

    user = db.query(UserDB).filter(UserDB.id == id).first()

    db.close()

    if user:
        return user

    return {"message": "User not found"}



@app.delete("/users/{id}")
def delete_user(id: int):

    db = SessionLocal()

    user = db.query(UserDB).filter(UserDB.id == id).first()

    if not user:
        db.close()
        return {"message": "User not found"}

    db.delete(user)

    db.commit()

    db.close()

    return {"message": "User deleted"}


@app.put("/users/{id}")
def update_user(id: int, updated_user: UserUpdate):

    db = SessionLocal()

    user = db.query(UserDB).filter(UserDB.id == id).first()

    if not user:
        db.close()
        return {"message": "User not found"}

    user.name = updated_user.name
    user.age = updated_user.age
    user.city = updated_user.city

    db.commit()

    db.refresh(user)

    db.close()

    return user