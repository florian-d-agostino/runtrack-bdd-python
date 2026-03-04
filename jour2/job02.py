import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="LaPlateforme"
)

mycursor = mydb.cursor()

mycursor.execute("CREATE TABLE IF NOT EXISTS etage ( id INT PRIMARY KEY AUTO_INCREMENT, nom VARCHAR(255), numero INT, superficie INT)")

mycursor.execute("CREATE TABLE IF NOT EXISTS salle ( id INT PRIMARY KEY AUTO_INCREMENT, nom VARCHAR(255), etage_id INT, capacite INT)")

print("Tables créees")

mycursor.close()
mydb.close()
