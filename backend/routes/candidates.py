from flask import Blueprint
from utils.jwt_handler import role_required

candidates_bp = Blueprint('candidates', __name__)

@candidates_bp.route('/candidates', methods=['GET'])
@role_required(['Admin', 'HiringManager'])
def get_candidates():
    return {'candidates': ['Alice', 'Bob', 'Charlie']}
