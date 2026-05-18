from flask import (
    render_template,
    redirect,
    url_for
)

from app.forms import StudentForm
from app.models import Student
from app.controllerAluno import ControllerAluno


def init_app(app):

    @app.route('/')
    def homepage():
        return render_template('index.html')

    @app.route('/sobre')
    def sobrepage():
        return render_template('sobre.html')

    @app.route('/contato')
    def contatopage():
        return render_template('contato.html')

    @app.route('/cadastro', methods=['GET', 'POST'])
    def cadastrar():

        form = StudentForm()

        if form.validate_on_submit():

            student = Student(
                form.nome.data,
                form.email.data,
                form.idade.data,
                form.sexo.data,
                form.matricula.data,
                form.cpf.data
            )

            ControllerAluno.cadastrar(student)

            return redirect(
                url_for('listar')
            )

        return render_template(
            'cadastraAluno.html',
            form=form
        )


    @app.route('/alunos')
    def listar():

        alunos = ControllerAluno.listar()

        return render_template(
            'listaAluno.html',
            alunos=alunos
        )