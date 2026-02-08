from flask import Blueprint, request, jsonify
from .models import Flows, FlowsView, Categories, Subcategories, Domains
from .database import dbSession, queryTable
from sqlalchemy import select
bp = Blueprint('services', __name__, url_prefix='/services')

## FLOWS services
@bp.route('getFlows', methods=['POST'])
def getFlows():
    results = []
    q = queryTable(request.get_json(), Flows)
    for obj in dbSession.scalars(q).all():
        results.append({
            'id': obj.ID,
            'date': obj.DATE,
            'type': obj.TYPE,
            'origin': obj.ORIGIN,
            'description': obj.DESCRIPTION,
            'insertdate': obj.INSERTDATE
        })
    return jsonify(results)

@bp.route('/addFlow', methods=['POST'])
def addFlow():
    r = request.get_json()
    dbSession.add(Flows.insert(date=str(r.get('date')), origin=r.get('origin'), type=r.get('type'), description=r.get('description'), value=r.get('value', 0)))
    dbSession.commit()
    return r

@bp.route('delFlows', methods=['DELETE'])
def delFlows():
    r = request.get_json()
    for id in r.get('id'):
        deletedItem = dbSession.get(Flows, id)
        if deletedItem:
            dbSession.delete(deletedItem)
        else:
            return "Record non trovato!"
    dbSession.commit()
    return r

@bp.route('getFlowsView', methods=['POST'])
def getFlowsView():
    results = []
    q = queryTable(request.get_json(), FlowsView)
    for obj in dbSession.scalars(q).all():
        results.append({
            'id': obj.ID,
            'date': obj.DATE,
            'type': obj.TYPE,
            'origin': obj.ORIGIN,
            'description': obj.DESCRIPTION,
            'value': obj.VALUE,
            'category': obj.CATEGORY,
            'subcategory': obj.SUBCATEGORY,
            'insertdate': obj.INSERTDATE
        })
    return jsonify(results)

## services
@bp.route('getCategories', methods=['POST'])
def getCategories():
    results = []
    q = select(Categories).order_by(Categories.ID)
    for obj in dbSession.scalars(q).all():
        results.append({
            'id': obj.ID,
            'label': obj.DESCRIPTION
        })
    return jsonify(results)

@bp.route('getSubcategories', methods=['POST'])
def getSubcategories():
    results = []
    q = select(Subcategories)
    idCategory = request.get_json().get('idcategory')
    if idCategory:
        q = q.where(Subcategories.IDCATEGORY == idCategory)
    q = q.order_by(Subcategories.ID)
    for obj in dbSession.scalars(q).all():
        results.append({
            'id': obj.ID,
            'label': obj.DESCRIPTION
        })
    return jsonify(results)

@bp.route('getDomains', methods=['POST'])
def getDomains():
    results = []
    q = select(Domains)
    idDomains = request.get_json().get('domains')
    if idDomains:
        q = q.where(Domains.DOMAIN == idDomains)
    q = q.order_by(Domains.CODE)
    for obj in dbSession.scalars(q).all():
        results.append({
            'domain': obj.DOMAIN,
            'id': obj.CODE,
            'label': obj.DESCRIPTION
        })
    return jsonify(results)
