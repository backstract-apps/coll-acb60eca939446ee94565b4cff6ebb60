from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Projects(BaseModel):
    title: Optional[str]=None
    description: Optional[str]=None
    finished_date: Optional[datetime.date]=None


class ReadProjects(BaseModel):
    title: Optional[str]=None
    description: Optional[str]=None
    finished_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class Media(BaseModel):
    project_id: Optional[int]=None
    location: Optional[str]=None
    caption: Optional[str]=None


class ReadMedia(BaseModel):
    project_id: Optional[int]=None
    location: Optional[str]=None
    caption: Optional[str]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    name: Optional[str]=None


class ReadCategories(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True


class ProjectCategories(BaseModel):
    project_id: Optional[int]=None
    category_id: Optional[int]=None


class ReadProjectCategories(BaseModel):
    project_id: Optional[int]=None
    category_id: Optional[int]=None
    class Config:
        from_attributes = True




class PostProjects(BaseModel):
    title: Optional[str]=None
    description: Optional[str]=None
    finished_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    finished_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PostMedia(BaseModel):
    project_id: Optional[int]=None
    location: Optional[str]=None
    caption: Optional[str]=None

    class Config:
        from_attributes = True



class PutMediaId(BaseModel):
    id: Optional[int]=None
    project_id: Optional[int]=None
    location: Optional[str]=None
    caption: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjectCategories(BaseModel):
    project_id: Optional[int]=None
    category_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutProjectCategoriesId(BaseModel):
    id: Optional[int]=None
    project_id: Optional[int]=None
    category_id: Optional[int]=None

    class Config:
        from_attributes = True

