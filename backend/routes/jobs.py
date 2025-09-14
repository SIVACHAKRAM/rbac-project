from flask import Blueprint
from utils.jwt_handler import role_required

jobs_bp = Blueprint('jobs', __name__)

@jobs_bp.route('/jobs', methods=['GET'])
@role_required(['Admin', 'Recruiter'])
def get_jobs():
    return {'jobs': ['Job A', 'Job B', 'Job C']}
