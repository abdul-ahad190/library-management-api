from pydantic import BaseModel

class BookCreate(BaseModel):
     title : str
     author : str
     price : int

class BookResponse(BaseModel):
     id : int
     title : str
     author : str
     price : int

class Config:
    from_attributes = True