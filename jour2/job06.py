import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="LaPlateforme"
)

mycursor = mydb.cursor()

mycursor.execute("SELECT SUM(capacite) FROM salle")

result = mycursor.fetchall()

print(f"Le nombre maximal de personnes est de {result[0][0]}")

mycursor.close()
mydb.close()
