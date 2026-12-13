from typing import Optional 
from pydantic import BaseModel

class TodoCreate(BaseModel):
    user_id: int
    title: str
    description: Optional[str] = None
    
class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    is_complted: Optional[bool] = None
    
    