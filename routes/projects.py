from flask import Blueprint, render_template, request, redirect
from flask_login import login_required, current_user
from models.project import Project
from app import db

project_bp = Blueprint('projects', __name__)

@project_bp.route('/projects')
@login_required
def list_projects():
    projetos = Project.query.filter_by(gerente_id=current_user.id).all()
    return render_template('projects.html', projetos=projetos)

@project_bp.route('/projects/new', methods=['GET', 'POST'])
@login_required
def new_project():
    if request.method == 'POST':
        p = Project(
            nome=request.form['nome'],
            status=request.form['status'],
            percentual=request.form['percentual'],
            gerente_id=current_user.id
        )
        db.session.add(p)
        db.session.commit()
        return redirect('/projects')
    return render_template('project_form.html')
