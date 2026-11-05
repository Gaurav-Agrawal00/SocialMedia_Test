from fastapi import FastAPI, Response ,status , HTTPException ,Depends
from fastapi.params import Body
app = FastAPI()
from pydantic import BaseModel
from typing import Optional , List
from random import randrange
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from . import models , schemas , utils
from sqlalchemy.orm import Session
from .database import engine,get_db
from .routers import post , user , auth

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


while True:
    try:
        conn = psycopg2.connect(host = 'localhost' , database = 'fastapi' , user = 'postgres' , password = 'tiger' , cursor_factory= RealDictCursor)
        cursor = conn.cursor()
        print('DataBase fetched succesfully!')
        break

    except Exception as error:
        print('Error : ' , error)
        time.sleep(2)
        


my_post = [{"Title" : "Name" , "Content" : "Gaurav" , "id" : 7361080020} , 
           {"Title" : "Fav location to visit" , "Content" : "Mandir" , "id" : 73}]

def find_post(id):
    posts = list(filter(lambda p : p['id'] == id , my_post))
    return posts[0] if posts else None
    

def find_index(id):
    for index , post in enumerate(my_post):
        if post['id'] == id:
            return index
    return None

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)

 
@app.get("/")
async def root():
    return {"message": "Hello World"}

# @app.get('/sqlalchemy')
# def test_posts(db : Session = Depends(get_db)):
#     posts = db.query(models.Post).all()
#     return {'details' : posts}


# @app.get("/posts")
# async def get_posts():
#     return {"message": "100 posts"}
