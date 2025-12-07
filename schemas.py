from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    is_premium: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    is_premium: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    resolution: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadProjects(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    resolution: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Designs(BaseModel):
    project_id: Optional[int]=None
    name: Optional[str]=None
    design_type: Optional[str]=None
    model_url: Optional[str]=None
    is_public: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadDesigns(BaseModel):
    project_id: Optional[int]=None
    name: Optional[str]=None
    design_type: Optional[str]=None
    model_url: Optional[str]=None
    is_public: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class AiGenerations(BaseModel):
    design_id: Optional[int]=None
    module_name: Optional[str]=None
    input_prompt: Optional[str]=None
    output_url: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadAiGenerations(BaseModel):
    design_id: Optional[int]=None
    module_name: Optional[str]=None
    input_prompt: Optional[str]=None
    output_url: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Materials(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    material_type: Optional[str]=None
    data_config: Optional[str]=None
    preview_url: Optional[str]=None
    is_public: Optional[int]=None
    created_at: Optional[Any]=None


class ReadMaterials(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    material_type: Optional[str]=None
    data_config: Optional[str]=None
    preview_url: Optional[str]=None
    is_public: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class DesignMaterials(BaseModel):
    design_id: int
    material_id: int
    usage_role: Optional[str]=None
    created_at: Optional[Any]=None


class ReadDesignMaterials(BaseModel):
    design_id: int
    material_id: int
    usage_role: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PutDesignsId(BaseModel):
    id: int = Field(...)
    project_id: Optional[int]=None
    name: Optional[str]=None
    design_type: Optional[str]=None
    model_url: Optional[str]=None
    is_public: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAiGenerationsId(BaseModel):
    id: int = Field(...)
    design_id: Optional[int]=None
    module_name: Optional[str]=None
    input_prompt: Optional[str]=None
    output_url: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostDesignMaterials(BaseModel):
    design_id: int = Field(...)
    material_id: int = Field(...)
    usage_role: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostMaterials(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    material_type: Optional[str]=None
    data_config: Optional[str]=None
    preview_url: Optional[str]=None
    is_public: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutDesignMaterialsDesignId(BaseModel):
    design_id: int = Field(...)
    material_id: int = Field(...)
    usage_role: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    is_premium: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAiGenerations(BaseModel):
    design_id: Optional[int]=None
    module_name: Optional[str]=None
    input_prompt: Optional[str]=None
    output_url: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostDesigns(BaseModel):
    project_id: Optional[int]=None
    name: Optional[str]=None
    design_type: Optional[str]=None
    model_url: Optional[str]=None
    is_public: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutMaterialsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    material_type: Optional[str]=None
    data_config: Optional[str]=None
    preview_url: Optional[str]=None
    is_public: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    resolution: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    is_premium: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    resolution: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAiGenerationsIdQueryParams(BaseModel):
    """Query parameter validation for get_ai_generations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAiGenerationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ai_generations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDesignMaterialsDesignIdQueryParams(BaseModel):
    """Query parameter validation for delete_design_materials_design_id"""
    design_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetDesignMaterialsDesignIdQueryParams(BaseModel):
    """Query parameter validation for get_design_materials_design_id"""
    design_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetDesignsIdQueryParams(BaseModel):
    """Query parameter validation for get_designs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDesignsIdQueryParams(BaseModel):
    """Query parameter validation for delete_designs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMaterialsIdQueryParams(BaseModel):
    """Query parameter validation for get_materials_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMaterialsIdQueryParams(BaseModel):
    """Query parameter validation for delete_materials_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
