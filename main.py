from database.models import *
from database.database import sessionlocal

from fastapi import FastAPI, Request
from pydantic import BaseModel

app = FastAPI(
    title = 'User Grabber'
)

@app.get('/')
def root():
    return {
        'message': 'hello, world! '
    }

class userRequest(BaseModel):
   username: str
   email: str
   password: str 


@app.post('/create_user')
def create_user(user: userRequest):
    userModel = User(
        username = user.username,
        email = user.email,
        password = user.password
    )
    db = sessionlocal()
    db.add(userModel)
    db.commit()
    db.close()
    return {'message': 'User added!'} 