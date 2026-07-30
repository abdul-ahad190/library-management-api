from fastapi import FastAPI
from src.database import Base, engine
from src.books.router import laibary_route

Base.metadata.create_all(engine)


app = FastAPI(title= "Book management system: ")
app.include_router(laibary_route)