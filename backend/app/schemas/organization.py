from pydantic import BaseModel,Field,ConfigDict
from typing import Optional
from datetime import datetime
from typing import List


class CreateOrganization(BaseModel):
    model_config=ConfigDict(str_strip_whitespace=True)
    name:str=Field(...,min_length=3,max_length=1000)
    description:Optional[str]=Field(None,max_length=5000)
    
class UpdateOrganization(BaseModel):
    model_config=ConfigDict(str_strip_whitespace=True)
    name:Optional[str]=Field(None,min_length=3,max_length=100)
    description:Optional[str]=Field(None,max_length=5000)

class ResponseOrganization(BaseModel):
    id:int
    owner_id:int
    name:str
    status:str
    description:Optional[str]=None
    created_at:datetime
    updated_at:datetime



class OrgPagination(BaseModel):
    page:int
    limit:int
    total:int
    total_page:int
    has_next:bool
    has_previous:bool
    organizations:List[ResponseOrganization]
