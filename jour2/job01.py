import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="LaPlateforme"
)

mycursor = mydb.cursor()

mycursor.execute("SELECT * FROM etudiants")

resultats = mycursor.fetchall()
for row in resultats:
    print(row)

mycursor.close()
mydb.close()
