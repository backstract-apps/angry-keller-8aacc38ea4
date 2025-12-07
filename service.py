from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def put_designs_id(db: Session, raw_data: schemas.PutDesignsId):
    id: int = raw_data.id
    project_id: int = raw_data.project_id
    name: str = raw_data.name
    design_type: str = raw_data.design_type
    model_url: str = raw_data.model_url
    is_public: int = raw_data.is_public
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Designs)
    query = query.filter(and_(models.Designs.id == id))
    designs_edited_record = query.first()

    if designs_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "is_public": is_public,
            "model_url": model_url,
            "created_at": created_at,
            "project_id": project_id,
            "updated_at": updated_at,
            "design_type": design_type,
        }.items():
            setattr(designs_edited_record, key, value)

        db.commit()
        db.refresh(designs_edited_record)

        designs_edited_record = (
            designs_edited_record.to_dict()
            if hasattr(designs_edited_record, "to_dict")
            else vars(designs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"designs_edited_record": designs_edited_record},
    }
    return res


async def get_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    projects_one = query.first()

    projects_one = (
        (
            projects_one.to_dict()
            if hasattr(projects_one, "to_dict")
            else vars(projects_one)
        )
        if projects_one
        else projects_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_one": projects_one},
    }
    return res


async def get_ai_generations_id(db: Session, id: int):

    query = db.query(models.AiGenerations)
    query = query.filter(and_(models.AiGenerations.id == id))

    ai_generations_one = query.first()

    ai_generations_one = (
        (
            ai_generations_one.to_dict()
            if hasattr(ai_generations_one, "to_dict")
            else vars(ai_generations_one)
        )
        if ai_generations_one
        else ai_generations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_generations_one": ai_generations_one},
    }
    return res


async def delete_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        projects_deleted = record_to_delete.to_dict()
    else:
        projects_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_deleted": projects_deleted},
    }
    return res


async def put_ai_generations_id(db: Session, raw_data: schemas.PutAiGenerationsId):
    id: int = raw_data.id
    design_id: int = raw_data.design_id
    module_name: str = raw_data.module_name
    input_prompt: str = raw_data.input_prompt
    output_url: str = raw_data.output_url
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.AiGenerations)
    query = query.filter(and_(models.AiGenerations.id == id))
    ai_generations_edited_record = query.first()

    if ai_generations_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "design_id": design_id,
            "created_at": created_at,
            "output_url": output_url,
            "module_name": module_name,
            "input_prompt": input_prompt,
        }.items():
            setattr(ai_generations_edited_record, key, value)

        db.commit()
        db.refresh(ai_generations_edited_record)

        ai_generations_edited_record = (
            ai_generations_edited_record.to_dict()
            if hasattr(ai_generations_edited_record, "to_dict")
            else vars(ai_generations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_generations_edited_record": ai_generations_edited_record},
    }
    return res


async def delete_ai_generations_id(db: Session, id: int):

    query = db.query(models.AiGenerations)
    query = query.filter(and_(models.AiGenerations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ai_generations_deleted = record_to_delete.to_dict()
    else:
        ai_generations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_generations_deleted": ai_generations_deleted},
    }
    return res


async def post_design_materials(db: Session, raw_data: schemas.PostDesignMaterials):
    design_id: int = raw_data.design_id
    material_id: int = raw_data.material_id
    usage_role: str = raw_data.usage_role
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "design_id": design_id,
        "created_at": created_at,
        "usage_role": usage_role,
        "material_id": material_id,
    }
    new_design_materials = models.DesignMaterials(**record_to_be_added)
    db.add(new_design_materials)
    db.commit()
    db.refresh(new_design_materials)
    design_materials_inserted_record = new_design_materials.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"design_materials_inserted_record": design_materials_inserted_record},
    }
    return res


async def get_materials(db: Session):

    query = db.query(models.Materials)

    materials_all = query.all()
    materials_all = (
        [new_data.to_dict() for new_data in materials_all]
        if materials_all
        else materials_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"materials_all": materials_all},
    }
    return res


async def delete_design_materials_design_id(db: Session, design_id: int):

    query = db.query(models.DesignMaterials)
    query = query.filter(and_(models.DesignMaterials.design_id == design_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        design_materials_deleted = record_to_delete.to_dict()
    else:
        design_materials_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"design_materials_deleted": design_materials_deleted},
    }
    return res


async def get_projects(db: Session):

    query = db.query(models.Projects)

    projects_all = query.all()
    projects_all = (
        [new_data.to_dict() for new_data in projects_all]
        if projects_all
        else projects_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_all": projects_all},
    }
    return res


async def get_design_materials_design_id(db: Session, design_id: int):

    query = db.query(models.DesignMaterials)
    query = query.filter(and_(models.DesignMaterials.design_id == design_id))

    design_materials_one = query.first()

    design_materials_one = (
        (
            design_materials_one.to_dict()
            if hasattr(design_materials_one, "to_dict")
            else vars(design_materials_one)
        )
        if design_materials_one
        else design_materials_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"design_materials_one": design_materials_one},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_materials(db: Session, raw_data: schemas.PostMaterials):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    material_type: str = raw_data.material_type
    data_config: str = raw_data.data_config
    preview_url: str = raw_data.preview_url
    is_public: int = raw_data.is_public
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "is_public": is_public,
        "created_at": created_at,
        "data_config": data_config,
        "preview_url": preview_url,
        "material_type": material_type,
    }
    new_materials = models.Materials(**record_to_be_added)
    db.add(new_materials)
    db.commit()
    db.refresh(new_materials)
    materials_inserted_record = new_materials.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"materials_inserted_record": materials_inserted_record},
    }
    return res


async def put_design_materials_design_id(
    db: Session, raw_data: schemas.PutDesignMaterialsDesignId
):
    design_id: int = raw_data.design_id
    material_id: int = raw_data.material_id
    usage_role: str = raw_data.usage_role
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.DesignMaterials)
    query = query.filter(and_(models.DesignMaterials.design_id == design_id))
    design_materials_edited_record = query.first()

    if design_materials_edited_record:
        for key, value in {
            "design_id": design_id,
            "created_at": created_at,
            "usage_role": usage_role,
            "material_id": material_id,
        }.items():
            setattr(design_materials_edited_record, key, value)

        db.commit()
        db.refresh(design_materials_edited_record)

        design_materials_edited_record = (
            design_materials_edited_record.to_dict()
            if hasattr(design_materials_edited_record, "to_dict")
            else vars(design_materials_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"design_materials_edited_record": design_materials_edited_record},
    }
    return res


async def get_designs(db: Session):

    query = db.query(models.Designs)

    designs_all = query.all()
    designs_all = (
        [new_data.to_dict() for new_data in designs_all] if designs_all else designs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"designs_all": designs_all},
    }
    return res


async def get_designs_id(db: Session, id: int):

    query = db.query(models.Designs)
    query = query.filter(and_(models.Designs.id == id))

    designs_one = query.first()

    designs_one = (
        (
            designs_one.to_dict()
            if hasattr(designs_one, "to_dict")
            else vars(designs_one)
        )
        if designs_one
        else designs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"designs_one": designs_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    username: str = raw_data.username
    is_premium: int = raw_data.is_premium
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "status": status,
        "username": username,
        "created_at": created_at,
        "is_premium": is_premium,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_designs_id(db: Session, id: int):

    query = db.query(models.Designs)
    query = query.filter(and_(models.Designs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        designs_deleted = record_to_delete.to_dict()
    else:
        designs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"designs_deleted": designs_deleted},
    }
    return res


async def get_design_materials(db: Session):

    query = db.query(models.DesignMaterials)

    design_materials_all = query.all()
    design_materials_all = (
        [new_data.to_dict() for new_data in design_materials_all]
        if design_materials_all
        else design_materials_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"design_materials_all": design_materials_all},
    }
    return res


async def get_ai_generations(db: Session):

    query = db.query(models.AiGenerations)

    ai_generations_all = query.all()
    ai_generations_all = (
        [new_data.to_dict() for new_data in ai_generations_all]
        if ai_generations_all
        else ai_generations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_generations_all": ai_generations_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_materials_id(db: Session, id: int):

    query = db.query(models.Materials)
    query = query.filter(and_(models.Materials.id == id))

    materials_one = query.first()

    materials_one = (
        (
            materials_one.to_dict()
            if hasattr(materials_one, "to_dict")
            else vars(materials_one)
        )
        if materials_one
        else materials_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"materials_one": materials_one},
    }
    return res


async def post_ai_generations(db: Session, raw_data: schemas.PostAiGenerations):
    design_id: int = raw_data.design_id
    module_name: str = raw_data.module_name
    input_prompt: str = raw_data.input_prompt
    output_url: str = raw_data.output_url
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "design_id": design_id,
        "created_at": created_at,
        "output_url": output_url,
        "module_name": module_name,
        "input_prompt": input_prompt,
    }
    new_ai_generations = models.AiGenerations(**record_to_be_added)
    db.add(new_ai_generations)
    db.commit()
    db.refresh(new_ai_generations)
    ai_generations_inserted_record = new_ai_generations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_generations_inserted_record": ai_generations_inserted_record},
    }
    return res


async def post_designs(db: Session, raw_data: schemas.PostDesigns):
    project_id: int = raw_data.project_id
    name: str = raw_data.name
    design_type: str = raw_data.design_type
    model_url: str = raw_data.model_url
    is_public: int = raw_data.is_public
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "name": name,
        "is_public": is_public,
        "model_url": model_url,
        "created_at": created_at,
        "project_id": project_id,
        "updated_at": updated_at,
        "design_type": design_type,
    }
    new_designs = models.Designs(**record_to_be_added)
    db.add(new_designs)
    db.commit()
    db.refresh(new_designs)
    designs_inserted_record = new_designs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"designs_inserted_record": designs_inserted_record},
    }
    return res


async def put_materials_id(db: Session, raw_data: schemas.PutMaterialsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    material_type: str = raw_data.material_type
    data_config: str = raw_data.data_config
    preview_url: str = raw_data.preview_url
    is_public: int = raw_data.is_public
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Materials)
    query = query.filter(and_(models.Materials.id == id))
    materials_edited_record = query.first()

    if materials_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "is_public": is_public,
            "created_at": created_at,
            "data_config": data_config,
            "preview_url": preview_url,
            "material_type": material_type,
        }.items():
            setattr(materials_edited_record, key, value)

        db.commit()
        db.refresh(materials_edited_record)

        materials_edited_record = (
            materials_edited_record.to_dict()
            if hasattr(materials_edited_record, "to_dict")
            else vars(materials_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"materials_edited_record": materials_edited_record},
    }
    return res


async def delete_materials_id(db: Session, id: int):

    query = db.query(models.Materials)
    query = query.filter(and_(models.Materials.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        materials_deleted = record_to_delete.to_dict()
    else:
        materials_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"materials_deleted": materials_deleted},
    }
    return res


async def post_projects(db: Session, raw_data: schemas.PostProjects):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    resolution: str = raw_data.resolution
    is_archived: int = raw_data.is_archived
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "created_at": created_at,
        "resolution": resolution,
        "updated_at": updated_at,
        "is_archived": is_archived,
    }
    new_projects = models.Projects(**record_to_be_added)
    db.add(new_projects)
    db.commit()
    db.refresh(new_projects)
    projects_inserted_record = new_projects.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_inserted_record": projects_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    username: str = raw_data.username
    is_premium: int = raw_data.is_premium
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "username": username,
            "created_at": created_at,
            "is_premium": is_premium,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_projects_id(db: Session, raw_data: schemas.PutProjectsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    resolution: str = raw_data.resolution
    is_archived: int = raw_data.is_archived
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))
    projects_edited_record = query.first()

    if projects_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "created_at": created_at,
            "resolution": resolution,
            "updated_at": updated_at,
            "is_archived": is_archived,
        }.items():
            setattr(projects_edited_record, key, value)

        db.commit()
        db.refresh(projects_edited_record)

        projects_edited_record = (
            projects_edited_record.to_dict()
            if hasattr(projects_edited_record, "to_dict")
            else vars(projects_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_edited_record": projects_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res
