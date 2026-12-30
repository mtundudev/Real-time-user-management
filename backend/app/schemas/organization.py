from datetime import datetime
from typing import List

from pydantic import BaseModel, ConfigDict, Field


class CreateOrganization(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(..., min_length=3, max_length=100)
    description: str | None = Field(default=None, max_length=5000)


class UpdateOrganization(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str | None = Field(default=None, min_length=3, max_length=100)
    description: str | None = Field(default=None, max_length=5000)


class ResponseOrganization(BaseModel):
    id: int
    owner_id: int
    name: str
    status: str
    description: str | None = None
    created_at: datetime
    updated_at: datetime


class OrgPagination(BaseModel):
    page: int
    limit: int
    total: int
    total_page: int
    has_next: bool
    has_previous: bool
    organizations: List[ResponseOrganization]
