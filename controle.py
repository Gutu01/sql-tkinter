from PyQt5 import uic, QtWidgets
import pymysql.connections

banco = pymysql.connections.Connection(
    host="localhost",
    user="root",
    passwd="",
    database="cadastro_aluno_estacio"
)

def funcao_principal():
    nome = formulario.lineEdit.text()
    matricula = formulario.lineEdit_2.text()
    curso = formulario.lineEdit_3.text()

    if(formulario.radioButton.isChecked()):
        perfil = "Aluno"
    elif(formulario.radioButton_2.isChecked()):
        perfil = "Professor"
    else:
        perfil = "Coordenador"

    cursor = banco.cursor()
    sql = "INSERT INTO usuario(nome, matricula, curso, perfil) VALUES (%s,%s,%s,%s)"
    dados = (str(nome), str(matricula), str(curso), perfil)

    cursor.execute(sql,dados)
    banco.commit()
    formulario.lineEdit.setText("")
    formulario.lineEdit_2.setText("")
    formulario.lineEdit_3.setText("")

app = QtWidgets.QApplication([])
formulario = uic.loadUi("cadastro.ui")
print('aaaaaaaaaaaaaaaa')
formulario.pushButton.clicked.connect(funcao_principal)
print('conectou')
formulario.show()
app.exec()