
from sqlalchemy.orm import Session
from models import User,Blog
from schemas import UserCreate,BlogCreate
import auth


def create_user(db: Session, user: UserCreate,):
    hashed = auth.hash_password(user.password)
    new_user = User(name=user.name, email=user.email, password=hashed,role=user.role)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def get_user_by_name(db: Session, name: str):
    return db.query(User).filter(User.name == name).first()

def get_user(db: Session):
    return db.query(User).all()



def get_blogs(db: Session):
    data= db.query(Blog).all()
    print(data)
    return data

def get_blog(db: Session, blog_id: int,):
    return db.query(Blog).filter(Blog.id == blog_id).first()

def create_blog(db: Session, blog: BlogCreate):
    db_blog = Blog(title=blog.title, description=blog.description)
    db.add(db_blog)
    db.commit()
    db.refresh(db_blog)
    return db_blog



