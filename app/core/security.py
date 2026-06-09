from passlib.context import CryptContext
from jose import JWTError
from datetime import datetime , timedelta 
import os 
from dotenv import load_dotenv
load_dotenv()

SECRETKEY=os.getenv("SECRETKEY")
ALGORITHM="HSB256"
TIME_ACCESS_TOKEN_MINUTES=30

Pwd_context=CryptContext(
    schemes=["bycrypt"],
    deprected="auto"
)


#making functions for hasing and verifying password 

def password_hashing(password:str):
    return Pwd_context.hash(password)

def password_verifying(plain_password:str , hashpassword:str):
    return Pwd_context.verify(
        plain_password , hashpassword
    )

