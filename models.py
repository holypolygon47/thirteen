from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship

class Alter(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True) 
    role: str 
    color_filter: str 
    is_awake: bool = True
    
    items: List["Item"] = Relationship(back_populates="owner")

class Item(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: Optional[str] = None 
    is_personal: bool = False
    
    owner_id: Optional[int] = Field(default=None, foreign_key="alter.id")
    owner: Optional[Alter] = Relationship(back_populates="items")