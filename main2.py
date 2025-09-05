import sqlite3



hospital = sqlite3.connect('hospital.db')
cursor = hospital.cursor()
hospital.commit()

#### SELECT
##               (TABELA)   coluna| valor alterado | quando acharmos o valor 
cursor.execute("SELECT * FROM pacientes WHERE cidade = 'São Paulo'")
hospital.commit()
print(cursor.fetchall())