from sqlalchemy.orm import Session

from Cat import Cat
from database import SessionLocal

def add_cat(name: str, breed: str):
    session = SessionLocal()
    try:
        new_cat = Cat(
            name=name,
            breed=breed
        )
        session.add(new_cat)
        session.commit()
        session.refresh(new_cat)
        return new_cat
    except Exception as e:
        session.rollback()
        raise e
    finally:
        session.close()


def get_cat_by_id(cat_id: int):
    session = SessionLocal()

    cat = session.query(Cat).filter(Cat.id == cat_id)
    session.close()

    if cat:
        return cat

    return None