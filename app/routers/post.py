from .. import schemas , models
from typing import List
from fastapi import status , Depends ,HTTPException , APIRouter , Response
from sqlalchemy.orm import Session
from ..database import get_db

router = APIRouter(
    prefix="/posts",
    tags=['Posts']
)

@router.get("/" , response_model=List[schemas.Post])
async def get_posts(db : Session = Depends(get_db)):
    # cursor.execute(""" SELECT * FROM posts """)
    # posts = cursor.fetchall()
    # print(posts)
    posts = db.query(models.Post).all()
    return posts

# @router.post("/posts")
# def create_posts(posts : Post ):
#     print(posts , posts.dict())
#     return {"your answer" : posts.Location}

@router.post("/" , status_code = status.HTTP_201_CREATED , response_model=schemas.Post)
def create_posts(post : schemas.PostBase , db : Session = Depends(get_db)):

    # #post_dict = posts.dict()
    # #post_dict['id'] = randrange(0,100000)
    # #my_post.routerend(post_dict)

    # cursor.execute(""" INSERT INTO posts (title , content , published) VALUES (%s , %s ,%s ) """ , (post.Title , post.Content , post.Publish))
    # conn.commit()

    new_post = models.Post(**post.dict())          #models.Post(title = post.title  , content = post.cotent , published = post.published)
    db.add(new_post)                                 #added post to the database
    db.commit()                                    #to auto commit and save the changes in the database
    db.refresh(new_post)                               #like returning in sql return the updated part
    return new_post

@router.get("/{id}" , response_model=schemas.Post)
def get_post(id : int , db : Session = Depends(get_db)):
    # # print(type(id) , id)
    # cursor.execute(""" SELECT * FROM posts WHERE id = %s""" , (str(id)))
    # post = cursor.fetchone()
    # # post = find_post(id)
    post = db.query(models.Post).filter(models.Post.id == id).first()     #first for single and all for the post complete check and before .first part it is like a sql query if we print it in terminal 

    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Your post with id :- {id} not found")


    return post

@router.delete('/{id}' , response_model=schemas.Post)
def delete_post(id : int ,  db : Session = Depends(get_db)):
    # # index = find_index(id)

    # cursor.execute(""" DELETE FROM posts WHERE id = %s returning *""" , ([id]))
    # deleted_post = cursor.fetchone()
    # conn.commit()

    deleted_post = db.query(models.Post).filter(models.Post.id == id)

    if deleted_post.first() is None:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail=f"post with id: {id} not exist")
    ## my_post.pop(index)
    deleted_post.delete(synchronize_session=False)
    db.commit()
    return Response (status_code= status.HTTP_204_NO_CONTENT)

@router.put('/{id}' , response_model=schemas.Post)
def update_post(id : int , post: schemas.PostBase , db : Session = Depends(get_db)):
    # # index = find_index(id)
    # # if index is None:
    # #     raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail=f"post with id: {id} not exist")
    # # post_dict = post.dict()
    # # post_dict['id'] = id
    # # my_post[index] = post_dict
    # cursor.execute(""" UPDATE posts SET title = %s , content = %s , published = %s  WHERE id = %s returning * """ , (post.Title , post.Content , post.Publish , id))
    # updated_post = cursor.fetchone()
    # conn.commit()

    query_post = db.query(models.Post).filter(models.Post.id == id)
    updated_post = query_post.first()
    if updated_post is None:
            raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail=f"post with id: {id} not exist")

    query_post.update(post.dict(),synchronize_session=False)
    db.commit()
    
    return query_post.first()