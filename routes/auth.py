from flask import Blueprint, render_template, redirect, request, url_for
from flask_login import login_user, logout_user
from models.user import User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(email=request.form['email']).first()
        if user and user.senha == request.form['senha']:
            login_user(user)
            return redirect(url_for('dashboard.home'))
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('auth.login'))
