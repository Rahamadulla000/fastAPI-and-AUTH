from fastapi import APIRouter,Depends,HTTPException
from jose import jwt, JWTError
from fastapi.security import OAuth2PasswordBearer
from fastapi.security import OAuth2PasswordRequestForm

import schemas
import services
import auth
import models

from sqlalchemy.orm import Session
from database import get_db

router=APIRouter()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/v1/login")

def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    try:
        payload = jwt.decode(token, auth.SECRET_KEY,
        algorithms=[auth.ALGORITHM])
        username = payload.get("sub")
        role = payload.get("role")
        user = services.get_user_by_name(db, username)
        user.role = role
        return user 
    # except JWTError:
    #     raise HTTPException(status_code=401, detail="Invalid token")
    except JWTError as e:
        print("JWT ERROR:", e)
        raise HTTPException(status_code=401, detail="Invalid token")

def require_roles(allowed_roles: list):
    def role_checker(user: models.User = Depends(get_current_user)):
        if user.role not in allowed_roles:
            raise HTTPException(
                status_code=403,
                detail="You are not authorized for this action"
            )
        return user
    return role_checker

@router.get("/profile")
def profile(current_user = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "role": current_user.role
    }

@router.post("/", response_model=schemas.UserResponse)
def create_user(blog: schemas.UserCreate, db: Session = Depends(get_db)):
    return services.create_user(db, blog)

@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = services.get_user_by_name(db, form_data.username)
    if not user or not auth.verify_password(form_data.password, user.password):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    token = auth.create_access_token({"sub": user.name, "role": user.role})
    return {"access_token": token, "token_type": "bearer"}


# @router.get("/{id}", response_model=schemas.UserResponse)
# def get_user_by_name(id: int, db: Session = Depends(get_db)):
#     return services.get_user_by_name(db, id)


@router.get("/", response_model=list[schemas.UserResponse])
def get_user(db: Session = Depends(get_db)):
    return services.get_user(db)



@router.post("/blogs", response_model=schemas.BlogResponse)
def create_blog(blog: schemas.BlogCreate, db: Session = Depends(get_db),user:models.User=Depends(require_roles(["admin"]))):
    return services.create_blog(db, blog)


@router.get("/blogs", response_model=list[schemas.BlogResponse])
def read_blogs(db: Session = Depends(get_db),user:models.User=Depends(require_roles(["admin","guest"]))):
    print("auth successful")
    return services.get_blogs(db)


# @router.get("/blogs/{blog_id}", response_model=schemas.BlogResponse)
# def read_blog(blog_id: int, db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
#     blog = services.get_blog(db, blog_id)
#     if not blog:
#         raise HTTPException(status_code=404, detail="Blog not found")
#     return blog
 


