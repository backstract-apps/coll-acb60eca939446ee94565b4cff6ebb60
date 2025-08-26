from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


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


async def post_projects(db: Session, raw_data: schemas.PostProjects):
    title: str = raw_data.title
    description: str = raw_data.description
    finished_date: datetime.date = raw_data.finished_date

    record_to_be_added = {
        "title": title,
        "description": description,
        "finished_date": finished_date,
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


async def put_projects_id(db: Session, raw_data: schemas.PutProjectsId):
    id: int = raw_data.id
    title: str = raw_data.title
    description: str = raw_data.description
    finished_date: datetime.date = raw_data.finished_date

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))
    projects_edited_record = query.first()

    if projects_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "description": description,
            "finished_date": finished_date,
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


async def get_media(db: Session):

    query = db.query(models.Media)

    media_all = query.all()
    media_all = (
        [new_data.to_dict() for new_data in media_all] if media_all else media_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"media_all": media_all},
    }
    return res


async def get_media_id(db: Session, id: int):

    query = db.query(models.Media)
    query = query.filter(and_(models.Media.id == id))

    media_one = query.first()

    media_one = (
        (media_one.to_dict() if hasattr(media_one, "to_dict") else vars(media_one))
        if media_one
        else media_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"media_one": media_one},
    }
    return res


async def post_media(db: Session, raw_data: schemas.PostMedia):
    project_id: int = raw_data.project_id
    location: str = raw_data.location
    caption: str = raw_data.caption

    record_to_be_added = {
        "caption": caption,
        "location": location,
        "project_id": project_id,
    }
    new_media = models.Media(**record_to_be_added)
    db.add(new_media)
    db.commit()
    db.refresh(new_media)
    media_inserted_record = new_media.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"media_inserted_record": media_inserted_record},
    }
    return res


async def put_media_id(db: Session, raw_data: schemas.PutMediaId):
    id: int = raw_data.id
    project_id: int = raw_data.project_id
    location: str = raw_data.location
    caption: str = raw_data.caption

    query = db.query(models.Media)
    query = query.filter(and_(models.Media.id == id))
    media_edited_record = query.first()

    if media_edited_record:
        for key, value in {
            "id": id,
            "caption": caption,
            "location": location,
            "project_id": project_id,
        }.items():
            setattr(media_edited_record, key, value)

        db.commit()
        db.refresh(media_edited_record)

        media_edited_record = (
            media_edited_record.to_dict()
            if hasattr(media_edited_record, "to_dict")
            else vars(media_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"media_edited_record": media_edited_record},
    }
    return res


async def delete_media_id(db: Session, id: int):

    query = db.query(models.Media)
    query = query.filter(and_(models.Media.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        media_deleted = record_to_delete.to_dict()
    else:
        media_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"media_deleted": media_deleted},
    }
    return res


async def get_categories(db: Session):

    query = db.query(models.Categories)

    categories_all = query.all()
    categories_all = (
        [new_data.to_dict() for new_data in categories_all]
        if categories_all
        else categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_all": categories_all},
    }
    return res


async def get_categories_id(db: Session, id: int):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    categories_one = query.first()

    categories_one = (
        (
            categories_one.to_dict()
            if hasattr(categories_one, "to_dict")
            else vars(categories_one)
        )
        if categories_one
        else categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_one": categories_one},
    }
    return res


async def post_categories(db: Session, raw_data: schemas.PostCategories):
    name: str = raw_data.name

    record_to_be_added = {"name": name}
    new_categories = models.Categories(**record_to_be_added)
    db.add(new_categories)
    db.commit()
    db.refresh(new_categories)
    categories_inserted_record = new_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_inserted_record": categories_inserted_record},
    }
    return res


async def put_categories_id(db: Session, raw_data: schemas.PutCategoriesId):
    id: int = raw_data.id
    name: str = raw_data.name

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))
    categories_edited_record = query.first()

    if categories_edited_record:
        for key, value in {"id": id, "name": name}.items():
            setattr(categories_edited_record, key, value)

        db.commit()
        db.refresh(categories_edited_record)

        categories_edited_record = (
            categories_edited_record.to_dict()
            if hasattr(categories_edited_record, "to_dict")
            else vars(categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_edited_record": categories_edited_record},
    }
    return res


async def delete_categories_id(db: Session, id: int):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        categories_deleted = record_to_delete.to_dict()
    else:
        categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_deleted": categories_deleted},
    }
    return res


async def get_project_categories(db: Session):

    query = db.query(models.ProjectCategories)

    project_categories_all = query.all()
    project_categories_all = (
        [new_data.to_dict() for new_data in project_categories_all]
        if project_categories_all
        else project_categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"project_categories_all": project_categories_all},
    }
    return res


async def get_project_categories_id(db: Session, id: int):

    query = db.query(models.ProjectCategories)
    query = query.filter(and_(models.ProjectCategories.id == id))

    project_categories_one = query.first()

    project_categories_one = (
        (
            project_categories_one.to_dict()
            if hasattr(project_categories_one, "to_dict")
            else vars(project_categories_one)
        )
        if project_categories_one
        else project_categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"project_categories_one": project_categories_one},
    }
    return res


async def post_project_categories(db: Session, raw_data: schemas.PostProjectCategories):
    project_id: int = raw_data.project_id
    category_id: int = raw_data.category_id

    record_to_be_added = {"project_id": project_id, "category_id": category_id}
    new_project_categories = models.ProjectCategories(**record_to_be_added)
    db.add(new_project_categories)
    db.commit()
    db.refresh(new_project_categories)
    project_categories_inserted_record = new_project_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "project_categories_inserted_record": project_categories_inserted_record
        },
    }
    return res


async def put_project_categories_id(
    db: Session, raw_data: schemas.PutProjectCategoriesId
):
    id: int = raw_data.id
    project_id: int = raw_data.project_id
    category_id: int = raw_data.category_id

    query = db.query(models.ProjectCategories)
    query = query.filter(and_(models.ProjectCategories.id == id))
    project_categories_edited_record = query.first()

    if project_categories_edited_record:
        for key, value in {
            "id": id,
            "project_id": project_id,
            "category_id": category_id,
        }.items():
            setattr(project_categories_edited_record, key, value)

        db.commit()
        db.refresh(project_categories_edited_record)

        project_categories_edited_record = (
            project_categories_edited_record.to_dict()
            if hasattr(project_categories_edited_record, "to_dict")
            else vars(project_categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"project_categories_edited_record": project_categories_edited_record},
    }
    return res


async def delete_project_categories_id(db: Session, id: int):

    query = db.query(models.ProjectCategories)
    query = query.filter(and_(models.ProjectCategories.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        project_categories_deleted = record_to_delete.to_dict()
    else:
        project_categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"project_categories_deleted": project_categories_deleted},
    }
    return res
