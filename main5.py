import sqlite3

hospital = sqlite3.connect('hospital.db')
cursor = hospital.cursor()
hospital.commit()

### update
##               (TABELA)   coluna| valor alterado | quando acharmos o valor 
cursor.execute("SELECT nome , data_internacao FROM pacientes ORDER BY data_internacao ASC;")
hospital.commit()
print(cursor.fetchall())