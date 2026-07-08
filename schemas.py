from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class PersonalBests(BaseModel):
    user_id: Optional[Union[int, float]]=None
    metric: str
    metric_value: float
    run_id: Optional[Union[int, float]]=None
    achieved_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadPersonalBests(BaseModel):
    user_id: Optional[Union[int, float]]=None
    metric: str
    metric_value: float
    run_id: Optional[Union[int, float]]=None
    achieved_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Runs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    run_date_dt: Any
    distance_km: float
    duration_seconds: int
    pace: Optional[str]=None
    notes: Optional[str]=None
    route_notes: Optional[str]=None
    is_pb: Optional[Union[int, float]]=None
    art_seed: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadRuns(BaseModel):
    user_id: Optional[Union[int, float]]=None
    run_date_dt: Any
    distance_km: float
    duration_seconds: int
    pace: Optional[str]=None
    notes: Optional[str]=None
    route_notes: Optional[str]=None
    is_pb: Optional[Union[int, float]]=None
    art_seed: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPersonalBests(BaseModel):
    user_id: Optional[int]=None
    metric: str = Field(..., max_length=50)
    metric_value: Any = Field(...)
    run_id: Optional[int]=None
    achieved_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPersonalBestsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    metric: str = Field(..., max_length=50)
    metric_value: Any = Field(...)
    run_id: Optional[int]=None
    achieved_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRuns(BaseModel):
    user_id: Optional[int]=None
    run_date_dt: str = Field(..., max_length=100)
    distance_km: Any = Field(...)
    duration_seconds: int = Field(...)
    pace: Optional[str]=None
    notes: Optional[str]=None
    route_notes: Optional[str]=None
    is_pb: Optional[int]=None
    art_seed: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRunsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    run_date_dt: str = Field(..., max_length=100)
    distance_km: Any = Field(...)
    duration_seconds: Union[int, float] = Field(...)
    pace: Optional[str]=None
    notes: Optional[str]=None
    route_notes: Optional[str]=None
    is_pb: Optional[Union[int, float]]=None
    art_seed: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetPersonalBestsIdQueryParams(BaseModel):
    """Query parameter validation for get_personal_bests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePersonalBestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_personal_bests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRunsIdQueryParams(BaseModel):
    """Query parameter validation for get_runs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRunsIdQueryParams(BaseModel):
    """Query parameter validation for delete_runs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
