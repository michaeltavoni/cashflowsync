from .config import Config
from sqlalchemy import create_engine, select, and_, or_
from sqlalchemy.orm import scoped_session, sessionmaker, declarative_base, DeclarativeBase

engine = create_engine(Config.DATABASE)
dbSession = scoped_session(sessionmaker(autocommit=False,
                                         autoflush=False,
                                         bind=engine))

class Base(DeclarativeBase):
    pass

# Base = declarative_base()
# Base.query = dbSession.query_property()

def init_db():
    import models
    Base.metadata.create_all(bind=engine)

def queryTable(request:dict, model:object):
    perPage = request.get('pagination', {'per_page': 25}).get('per_page', 25)
    page = (request.get('pagination', {'page': 1}).get('page', 1)-1)*perPage
    filters = request.get('filters', [])
    query = select(model).limit(perPage).offset(page)
    if len(filters)>0:
        for filter in filters:
            query = query.where(parseConditions(filter, model))
    print(query)
    return query

def parseConditions(filter:list, model:object):
    whereConditions = []
    if len(filter.get('conditions', [])) > 0:
        for condition in filter.get('conditions'):
            if condition.get('field') and condition.get('value'):
                column = getattr(model, condition.get('field'))
                if condition.get('operator', None) == 'GREATER':
                    whereConditions.append(column > condition.get('value'))
                elif condition.get('operator', None) == 'LOWER':
                    whereConditions.append(column < condition.get('value'))
                elif condition.get('operator', None) == 'LOWER_EQUAL':
                    whereConditions.append(column <= condition.get('value'))
                elif condition.get('operator', None) == 'GREATER_EQUAL':
                    whereConditions.append(column >= condition.get('value'))
                elif condition.get('operator', None) == 'EQUAL':
                    whereConditions.append(column == condition.get('value'))
                elif condition.get('operator', None) == 'NOT_EQUAL':
                    whereConditions.append(column != condition.get('value'))
                elif condition.get('operator', None) == 'LIKE':
                    whereConditions.append(column.like(condition.get('value')))
    if filter.get('logic', None):
        if filter.get('logic') == 'AND':
            return and_(*whereConditions)
        elif filter.get('logic') == 'OR':
            return or_(*whereConditions)


