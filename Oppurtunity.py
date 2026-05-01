from flask import Blueprint, request, jsonify
from models import Opportunity
from extensions import db
from flask_login import login_required, current_user

op_bp = Blueprint('opportunity', __name__)

@op_bp.route('/opportunities', methods=['GET'])
@login_required
def get_opportunities():
    
    opps = Opportunity.query.filter_by(admin_id=current_user.id).all()
    return jsonify([opp.to_dict() for opp in opps]), 200

@op_bp.route('/opportunities', methods=['POST'])
@login_required
def create_opportunity():
    data = request.get_json()
    
    new_opp = Opportunity(
        name=data.get('name'),
        duration=data.get('duration'),
        start_date=data.get('start_date'),
        description=data.get('description'),
        skills=','.join(data.get('skills', [])),
        category=data.get('category'),
        future_opportunities=data.get('future_opportunities'),
        max_applicants=data.get('max_applicants'),
        admin_id=current_user.id
    )
    db.session.add(new_opp)
    db.session.commit()
    
    return jsonify(new_opp.to_dict()), 201

@op_bp.route('/opportunities/<int:id>', methods=['PUT'])
@login_required
def update_opportunity(id):
    
    opp = Opportunity.query.filter_by(id=id, admin_id=current_user.id).first()
    if not opp:
        return jsonify({'error': 'Opportunity not found'}), 404
        
    data = request.get_json()
    opp.name = data.get('name', opp.name)
    opp.duration = data.get('duration', opp.duration)
    opp.start_date = data.get('start_date', opp.start_date)
    opp.description = data.get('description', opp.description)
    if 'skills' in data:
        opp.skills = ','.join(data.get('skills'))
    opp.category = data.get('category', opp.category)
    opp.future_opportunities = data.get('future_opportunities', opp.future_opportunities)
    opp.max_applicants = data.get('max_applicants', opp.max_applicants)
    
    db.session.commit()
    return jsonify(opp.to_dict()), 200

@op_bp.route('/opportunities/<int:id>', methods=['DELETE'])
@login_required
def delete_opportunity(id):
    
    opp = Opportunity.query.filter_by(id=id, admin_id=current_user.id).first()
    if not opp:
        return jsonify({'error': 'Opportunity not found'}), 404
        
    db.session.delete(opp)
    db.session.commit()
    return jsonify({'message': 'Deleted successfully'}), 200