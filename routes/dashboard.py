from flask import Blueprint, render_template
from flask_login import login_required
from models.project import Project

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/dashboard')
@login_required
def home():
    total = Project.query.count()
    concluidos = Project.query.filter_by(status='Concluído').count()
    return render_template('dashboard.html', total=total, concluidos=concluidos)
