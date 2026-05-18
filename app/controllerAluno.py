from app.models import Student

class ControllerAluno:

    AlunoList = []

    @classmethod
    def cadastrar(cls, aluno: Student):
        cls.AlunoList.append(aluno)

    @classmethod
    def listar(cls):
        return cls.AlunoList.copy()

    @classmethod
    def printAluno(cls):
        for aluno in cls.AlunoList:
            print(aluno.getInfo())

    @classmethod
    def getAlunoList(cls):
        data = []
        for st in cls.AlunoList.copy():
            data.append(st.getInfo())
        return data
