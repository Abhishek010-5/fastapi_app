from jose import JWSError, jwt 
from datetime import datetime, timedelta
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from .import schemas, database, models
from sqlalchemy.orm import Session
from .config import settings

oauth2_scheme = OAuth2PasswordBearer(tokenUrl='login')
#SECRECT_KEY
#Algorithm
#Expriation time

SECRET_KEY =  settings.secret_key
ALGORITHM = settings.algorithm
ACCESS_TOKEN_EXPIRES_IN_MINUTES = settings.access_token_expire_minutes

def creat_access_token(data:dict):
    to_encode = data.copy()
    expiers = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRES_IN_MINUTES)
    to_encode.update({'exp':expiers})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt
    
def verify_access_token(token:str, credentails_expectation):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        id:str = payload.get("user_id")
        
        if id is None:
            raise credentails_expectation
        token_data = schemas.TokenData(id=id)
    except JWSError as e:
        print(e)
        raise credentails_expectation
    except AssertionError as e:
        print(e)
        raise credentails_expectation
    return token_data
    
    
def get_current_user(token:str  = Depends(oauth2_scheme), db:Session = Depends(database.get_db)):
    credentials_exception = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=f"Could not validate credentials", headers="WWW-Authenticate Bearer")
    token = verify_access_token(token, credentials_exception)
    
    user = db.query(models.User).filter(models.User.id == token.id).first()
    
    return user