import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="LaPlateforme"
)

mycursor = mydb.cursor()

mycursor.execute("SELECT nom, capacite FROM salle")

result = mycursor.fetchall()

for row in result:
    print(row)

mycursor.close()
mydb.close()
