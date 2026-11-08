from jose import JWTError, jwt
from datetime import datetime, timedelta
from . import schemas

#SECRET_KEY
#Algorithm
#Expriation time

SECRET_KEY = "32be8f8702fd8e5a145d9f52b8a6dcfec9f6e12371e6953aac59b121c32fd492"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def Create_access_token(data: dict):
    to_encode = data.copy()   

    expire = datetime.now() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_access_token(token: str, crentials_exception):

    try:
             
        payload = jwt.decode(token, SECRET_KEY, algorithms=ALGORITHM)

        id: str = payload.get("users_id")

        if id in None:
            raise crentials_exception
        token_data = schemas.TokenData(id=id)
    except JWTError:
        raise crentials_exception