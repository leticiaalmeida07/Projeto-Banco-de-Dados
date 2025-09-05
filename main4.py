import sqlite3

hospital = sqlite3.connect('hospital.db')
cursor = hospital.cursor()
hospital.commit()

#### SELECT 
cursor.execute("SELECT * FROM pacientes WHERE plano_saude = 'Unimed'")
hospital.commit()
print(cursor.fetchall())
