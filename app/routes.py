from flask import Blueprint, render_template, redirect, url_for, request, flash, abort
from . import db
from .models import Transaction
from .forms import TransactionForm
from sqlalchemy import desc
from decimal import Decimal
from datetime import date
from flask_login import current_user, login_required

bp = Blueprint('main', __name__)

@bp.route('/')
@login_required
def index():

    transacoes = Transaction.query.filter_by(user_id=current_user.id).order_by(desc(Transaction.date)).all()

    total_receitas = sum((t.amount for t in transacoes if t.type == 'receita'), Decimal('0'))
    total_despesas = sum((t.amount for t in transacoes if t.type == 'despesa'), Decimal('0'))
    saldo = total_receitas - total_despesas

    return render_template(
        'index.html',
        transacoes=transacoes,
        total_receitas=total_receitas,
        total_despesas=total_despesas,
        saldo=saldo
    )

@bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    form = TransactionForm()
    if form.validate_on_submit():
        tx_date = form.date.data if form.date.data else date.today()
        t = Transaction(
            description=form.description.data.strip(),
            type=form.type.data,
            amount=form.amount.data,
            date=tx_date,
            user_id=current_user.id
        )
        db.session.add(t)
        db.session.commit()
        flash('Transação adicionada com sucesso.', 'success')
        return redirect(url_for('main.index'))
    return render_template('create.html', form=form)

@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    t = Transaction.query.get_or_404(id)

    if t.user_id != current_user.id:
        abort(403)

    form = TransactionForm(obj=t)
    if form.validate_on_submit():
        t.description = form.description.data.strip()
        t.type = form.type.data
        t.amount = form.amount.data
        t.date = form.date.data if form.date.data else t.date
        db.session.commit()
        flash('Transação atualizada.', 'success')
        return redirect(url_for('main.index'))
    return render_template('edit.html', form=form, transaction=t)

@bp.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete(id):
    t = Transaction.query.get_or_404(id)
    if t.user_id != current_user.id:
        abort(403)
    db.session.delete(t)
    db.session.commit()
    flash('Transação removida.', 'warning')
    return redirect(url_for('main.index'))
