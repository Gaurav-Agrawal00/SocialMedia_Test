from fastapi import status , Depends ,HTTPException , APIRouter , Response
from .. import database , schemas , utils , models , oauth2
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session


router = APIRouter(tags=['Authentication'])

@router.post('/login')
def login(user_cred : OAuth2PasswordRequestForm = Depends() ,db : Session = Depends(database.get_db)):
    # user_cred send data in form of {"username": "jdsinfn" , "password" : 'nsdjnjkf}
    user = db.query(models.User).filter(models.User.email == user_cred.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="invalid credentials")

    if not utils.verify(user_cred.password,user.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="invalid credentials")

#create and return token
    access_token = oauth2.create_access_token(data={"user_id" : user.id})

    return {"access_token" : access_token , "token_type" : "bearer"}