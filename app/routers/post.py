from .. import schemas, models, oauth2
from typing import List, Optional
from fastapi import status, Depends, HTTPException, APIRouter, Response
from sqlalchemy import func
from sqlalchemy.orm import Session
from ..database import get_db

router = APIRouter(prefix="/posts", tags=["Posts"])


@router.get("/", response_model=List[schemas.PostOut])
# @router.get("/" , response_model=List[schemas.Post])
def get_posts(
    db: Session = Depends(get_db),
    current_user: int = Depends(oauth2.get_current_user),
    limit: int = 10,
    skip: int = 0,
    search: Optional[str] = "",
):
    # # cursor.execute(""" SELECT * FROM posts """)
    # # posts = cursor.fetchall()
    # # print(posts)
    # posts = (
    #     db.query(models.Post)
    #     .filter(models.Post.title.icontains(search))
    #     .limit(limit)
    #     .offset(skip)
    #     .all()
    # )
    posts = (
        db.query(models.Post, func.count(models.Vote.post_id).label("Votes"))
        .join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True)
        .filter(models.Post.title.icontains(search))
        .group_by(models.Post.id)
        .order_by(func.count(models.Vote.post_id).desc())
        .limit(limit)
        .offset(skip)
        .all()
    )
    return posts


# @router.post("/posts")
# def create_posts(posts : Post ):
#     print(posts , posts.dict())
#     return {"your answer" : posts.Location}


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.Post)
def create_posts(
    post: schemas.PostBase,
    db: Session = Depends(get_db),
    current_user: int = Depends(oauth2.get_current_user),
):

    # #post_dict = posts.dict()
    # #post_dict['id'] = randrange(0,100000)
    # #my_post.routerend(post_dict)

    # cursor.execute(""" INSERT INTO posts (title , content , published) VALUES (%s , %s ,%s ) """ , (post.Title , post.Content , post.Publish))
    # conn.commit()

    print(current_user.id)
    new_post = models.Post(
        **post.model_dump(), owner_id=current_user.id
    )  # **post.model_dump() also **post.dict()       #models.Post(title = post.title  , content = post.cotent , published = post.published)
    db.add(new_post)  # added post to the database
    db.commit()  # to auto commit and save the changes in the database
    db.refresh(new_post)  # like returning in sql return the updated part

    return new_post


@router.get("/{id}", response_model=schemas.PostOut)
def get_post(
    id: int,
    db: Session = Depends(get_db),
    current_user: int = Depends(oauth2.get_current_user),
):
    # # print(type(id) , id)
    # cursor.execute(""" SELECT * FROM posts WHERE id = %s""" , (str(id)))
    # post = cursor.fetchone()
    # # post = find_post(id)
    # post = (
    #     db.query(models.Post).filter(models.Post.id == id).first()
    # )  # first for single and all for the post complete check and before .first part it is like a sql query if we print it in terminal
    post = (
        db.query(models.Post, func.count(models.Vote.post_id).label("Votes"))
        .join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True)
        .filter(models.Post.id == id )
        .group_by(models.Post.id)
        .first()
    )
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Your post with id :- {id} not found",
        )

    return post


@router.delete("/{id}", response_model=schemas.Post)
def delete_post(
    id: int,
    db: Session = Depends(get_db),
    current_user: int = Depends(oauth2.get_current_user),
):
    # # index = find_index(id)

    # cursor.execute(""" DELETE FROM posts WHERE id = %s returning *""" , ([id]))
    # deleted_post = cursor.fetchone()
    # conn.commit()

    deleted_post = db.query(models.Post).filter(models.Post.id == id)
    post = deleted_post.first()
    if post is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"post with id: {id} not exist",
        )

    if post.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not authorized to delete this post",
        )

    ## my_post.pop(index)
    deleted_post.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.put("/{id}", response_model=schemas.Post)
def update_post(
    id: int,
    post: schemas.PostBase,
    db: Session = Depends(get_db),
    current_user: int = Depends(oauth2.get_current_user),
):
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
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"post with id: {id} not exist",
        )

    if updated_post.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not authorized to update this post",
        )

    query_post.update(post.dict(), synchronize_session=False)
    db.commit()

    return query_post.first()


# my_post = [{"Title" : "Name" , "Content" : "Gaurav" , "id" : 7361080020} ,
#            {"Title" : "Fav location to visit" , "Content" : "Mandir" , "id" : 73}]

# def find_post(id):
#     posts = list(filter(lambda p : p['id'] == id , my_post))
#     return posts[0] if posts else None


# def find_index(id):
#     for index , post in enumerate(my_post):
#         if post['id'] == id:
#             return index
#     return None
