import sqlite3

hospital = sqlite3.connect('hospital.db')
cursor = hospital.cursor()
hospital.commit()

#### SELECT 
cursor.execute("SELECT * FROM pacientes WHERE idade > 40")
hospital.commit()
print(cursor.fetchall())
