from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange

from app import controllerAluno
from app.models import Student 


from wtforms import (
    StringField,
    IntegerField,
    SubmitField
)

from wtforms.validators import (
    DataRequired,
    Email,
    NumberRange
)

class StudentForm(FlaskForm):
    nome = StringField("Nome", validators=[DataRequired()])
    email = StringField("Email", validators=[DataRequired(), Email()])
    idade = IntegerField("Idade", validators=[DataRequired(), NumberRange(min=0, max=100)])
    sexo = StringField("Sexo", validators=[DataRequired()])
    matricula = StringField("Matrícula", validators=[DataRequired()])
    cpf = StringField("CPF", validators=[DataRequired()])
    btnSubmit = SubmitField("Cadastrar")

    def salvarAluno(self):
        aluno = Student(
            nome=self.nome.data,
            email=self.email.data,
            idade=self.idade.data,
            sexo=self.sexo.data,
            matricula=self.matricula.data,
            cpf=self.cpf.data,
        )
        controllerAluno.saveAluno(aluno)

