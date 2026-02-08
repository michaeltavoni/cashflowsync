from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, select
from typing import Optional, List
from datetime import datetime
from .database import Base

class Flows(Base):
    __tablename__='FLOWS'
    ID: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    DATE: Mapped[int] 
    DAY: Mapped[int]
    MONTH: Mapped[int]
    YEAR: Mapped[int]
    ORIGIN: Mapped[str] = mapped_column(String(20))
    TYPE: Mapped[str] = mapped_column(String(10)) 
    DESCRIPTION: Mapped[str] = mapped_column(String(500))
    VALUE: Mapped[float] 
    IDSUBCATEGORY: Mapped[int]
    IDEXCEPTION: Mapped[int]
    INSERTDATE: Mapped[int]
    EDITDATE: Mapped[int]

    def insert(date:str, origin:str, type:str, description:str, value:float):
        dateTmp = datetime.strptime(date, '%Y%m%d')
        today = datetime.today().strftime(format='%Y%m%d%H%M%S')
        flow = Flows(
            DATE = int(date),
            DAY = dateTmp.day,
            MONTH = dateTmp.month,
            YEAR = dateTmp.year,
            ORIGIN = origin,
            TYPE = type,
            DESCRIPTION = description,
            VALUE = value,
            INSERTDATE = today
        )
        return flow
    
class FlowsView(Base):
    __tablename__ = 'FLOWSVIEW'
    ID: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    DATE: Mapped[int] 
    DAY: Mapped[int]
    MONTH: Mapped[int]
    YEAR: Mapped[int]
    ORIGIN: Mapped[str] = mapped_column(String(20))
    TYPE: Mapped[str] = mapped_column(String(10)) 
    DESCRIPTION: Mapped[str] = mapped_column(String(500))
    VALUE: Mapped[float] 
    SUBCATEGORY: Mapped[str] = mapped_column(String(250))
    CATEGORY: Mapped[str] = mapped_column(String(250))
    INSERTDATE: Mapped[int]
    EDITDATE: Mapped[int]

class Categories(Base):
    __tablename__ = 'CATEGORIES'
    ID: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    DESCRIPTION: Mapped[str] = mapped_column(String(250))

class Subcategories(Base):
    __tablename__ = 'SUBCATEGORIES'
    IDCATEGORY: Mapped[int]
    ID: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    DESCRIPTION: Mapped[str] = mapped_column(String(250))

class Allocations(Base):
    __tablename__ = 'ALLOCATIONS'
    ID: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    DESCRIPTION: Mapped[str] = mapped_column(String(250))
    IDSUBCATEGORY: Mapped[int]
    EDITDATE: Mapped[int]

class Exceptions(Base):
    __tablename__ = 'EXCEPTIONS'
    ID: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    DESCRIPTION: Mapped[str] = mapped_column(String(250))
    EDITDATE: Mapped[int]

class Domains(Base):
    __tablename__ = 'DOMAINS'
    DOMAIN: Mapped[str] = mapped_column(primary_key=True)
    CODE: Mapped[str] = mapped_column(primary_key=True)
    DESCRIPTION: Mapped[str] = mapped_column(String(250))
    ORDERING: Mapped[int]