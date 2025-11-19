from flask import Blueprint, render_template, redirect, url_for, flash, request
from .forms import RegisterForm, LoginForm
from . import db, login_manager
from .models import User
from flask_login import login_user, logout_user, current_user, login_required

bp = Blueprint('auth', __name__, url_prefix='/auth')

@bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))

    form = RegisterForm()
    if form.validate_on_submit():

        existing = User.query.filter_by(email=form.email.data.lower()).first()
        if existing:
            flash('Email já cadastrado. Faça login ou use outro email.', 'warning')
            return redirect(url_for('auth.register'))

        user = User(
            name=form.name.data.strip(),
            email=form.email.data.strip().lower()
        )
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()

        flash('Conta criada com sucesso. Faça login.', 'success')
        return redirect(url_for('auth.login'))
    return render_template('register.html', form=form)

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))

    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data.strip().lower()).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember.data)
            flash('Login realizado com sucesso.', 'success')
            next_page = request.args.get('next')

            return redirect(next_page or url_for('main.index'))
        flash('Email ou senha inválidos.', 'danger')

    return render_template('login.html', form=form)

@bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Você foi desconectado.', 'info')
    return redirect(url_for('main.index'))


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))
