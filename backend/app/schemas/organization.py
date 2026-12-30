from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from typing import List,Literal


class CreateOrganization(BaseModel):
    name:str
    description:Optional[str]=None
    
class UpdateOrganization(BaseModel):
    name:Optional[str]=None
    description:Optional[str]=None

class AchieveOrganization(BaseModel):
    status:Literal["achieved"]="achieved"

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
    total_page:int
    has_next:bool
    has_previous:bool
    organizations:List[ResponseOrganization]
