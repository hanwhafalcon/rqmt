from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List
from ..models.requirement import RequirementCategory, LinkType


# Folder Schemas
class FolderBase(BaseModel):
    name: str
    description: Optional[str] = None
    parent_id: Optional[int] = None


class FolderCreate(FolderBase):
    pass


class FolderUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    parent_id: Optional[int] = None


class FolderResponse(FolderBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# Requirement Schemas
class RequirementBase(BaseModel):
    identifier: str
    title: str
    description: str
    category: RequirementCategory = RequirementCategory.UNKNOWN
    priority: str = "medium"
    status: str = "draft"
    folder_id: Optional[int] = None


class RequirementCreate(BaseModel):
    title: str
    description: str
    folder_id: Optional[int] = None
    priority: str = "medium"
    status: str = "draft"


class RequirementUpdate(BaseModel):
    identifier: Optional[str] = None
    title: Optional[str] = None
    description: Optional[str] = None
    category: Optional[RequirementCategory] = None
    priority: Optional[str] = None
    status: Optional[str] = None
    folder_id: Optional[int] = None


class RequirementResponse(RequirementBase):
    id: int
    actor: Optional[str] = None
    verb: Optional[str] = None
    entity: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# Requirement Link Schemas
class RequirementLinkCreate(BaseModel):
    source_id: int
    target_id: int
    link_type: LinkType
    description: Optional[str] = None


class RequirementLinkResponse(BaseModel):
    id: int
    source_id: int
    target_id: int
    link_type: LinkType
    description: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


# NLP Analysis Schema
class RequirementAnalysis(BaseModel):
    category: RequirementCategory
    actor: Optional[str] = None
    verb: Optional[str] = None
    entity: Optional[str] = None
