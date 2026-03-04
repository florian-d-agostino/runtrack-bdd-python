import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="LaPlateforme"
)

mycursor = mydb.cursor()

mycursor.execute("SELECT SUM(superficie) FROM etage")

result = mycursor.fetchall()

print(f"La superficie de la Plateforme est de : {result[0][0]}m²")

mycursor.close()
mydb.close()