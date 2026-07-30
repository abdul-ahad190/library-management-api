from sqlalchemy.orm import Session
from src.books.model import Book
from src.books.schema import BookCreate, BookResponse
from fastapi import HTTPException

def create_book(database, body: BookCreate):
    new_book = Book(**body.model_dump())

    database.add(new_book)
    database.commit()
    database.refresh(new_book)
    return new_book


def get_all_book(database):
    get_data = database.query(Book).all()
    return get_data


def get_one_book(database,book_id):
    onebook = database.query(Book).get(book_id)

    if not onebook:
        raise HTTPException(404,detail="Not Found")

    return onebook


def get_update(book_id: int, body: BookCreate, database: Session):
    onebook = database.get(Book, book_id)

    if not onebook:
        raise HTTPException(404, detail="Not Found")

    update_data = body.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(onebook, field, value)

    database.commit()
    database.refresh(onebook)
    return onebook


def delete(book_id:int,database:Session):
    book_to_delete =database.query(Book).get(book_id)
       
    if not book_to_delete:
        raise HTTPException(404,detail="Not Found")


    database.delete(book_to_delete)
    database.commit()

    return None