from flask_wtf import FlaskForm
from wtforms import StringField, DecimalField, SelectField, DateField, SubmitField, PasswordField, BooleanField
from wtforms.validators import DataRequired, Length, NumberRange, Optional, Email, EqualTo

class TransactionForm(FlaskForm):
    description = StringField(
        'Descrição',
        validators=[DataRequired(message="Descrição obrigatória."), Length(max=200)]
    )
    type = SelectField(
        'Tipo',
        choices=[('despesa', 'Despesa'), ('receita', 'Receita')],
        validators=[DataRequired(message="Escolha o tipo.")]
    )
    amount = DecimalField(
        'Valor',
        places=2,
        rounding=None,
        validators=[DataRequired(message="Valor obrigatório."), NumberRange(min=0.01, message="Valor deve ser positivo.")]
    )
    date = DateField(
        'Data',
        format='%Y-%m-%d',
        validators=[Optional()],
        description='Formato: YYYY-MM-DD'
    )
    submit = SubmitField('Salvar')

class RegisterForm(FlaskForm):
    name = StringField('Nome', validators=[DataRequired(), Length(min=2, max=120)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Senha', validators=[DataRequired(), Length(min=6)])
    confirm = PasswordField('Confirme a Senha', validators=[DataRequired(), EqualTo('password', message='As senhas devem ser iguais.')])
    submit = SubmitField('Registrar')

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Senha', validators=[DataRequired()])
    remember = BooleanField('Lembrar-me')
    submit = SubmitField('Entrar')
