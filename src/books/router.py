from fastapi import APIRouter, Depends,status
from src.books import controller
from sqlalchemy.orm import Session
from src.database import get_db
from src.books.schema import BookCreate, BookResponse

laibary_route = APIRouter(prefix="/books")


@laibary_route.post("/create_books", response_model=BookResponse,status_code=status.HTTP_201_CREATED)
def create_book(body: BookCreate, database: Session = Depends(get_db)):
    return controller.create_book(database, body)


@laibary_route.get("/get_all_books", response_model=list[BookResponse], status_code=status.HTTP_200_OK)
def get_all_books(database: Session = Depends(get_db)):
    return controller.get_all_book(database)


@laibary_route.get("/get_one_book/{book_id}",response_model=BookResponse,status_code = status.HTTP_200_OK)
def get_one_book(book_id,database:Session = Depends(get_db)):
    return controller.get_one_book(database,book_id)

@laibary_route.delete("/delete/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, database: Session = Depends(get_db)):
    return controller.delete(book_id, database)