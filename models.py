from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    username = Column(String, primary_key=False )
    is_premium = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Projects(Base):
    __tablename__ = 'projects'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    resolution = Column(String, primary_key=False )
    is_archived = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Designs(Base):
    __tablename__ = 'designs'
    id = Column(Integer, primary_key=True, autoincrement=True )
    project_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    design_type = Column(String, primary_key=False )
    model_url = Column(String, primary_key=False )
    is_public = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class AiGenerations(Base):
    __tablename__ = 'ai_generations'
    id = Column(Integer, primary_key=True, autoincrement=True )
    design_id = Column(Integer, primary_key=False )
    module_name = Column(String, primary_key=False )
    input_prompt = Column(String, primary_key=False )
    output_url = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Materials(Base):
    __tablename__ = 'materials'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    material_type = Column(String, primary_key=False )
    data_config = Column(String, primary_key=False )
    preview_url = Column(String, primary_key=False )
    is_public = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class DesignMaterials(Base):
    __tablename__ = 'design_materials'
    design_id = Column(Integer, primary_key=True )
    material_id = Column(Integer, primary_key=True )
    usage_role = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


