import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="LaPlateforme"
)

mycursor = mydb.cursor()

mycursor.execute("INSERT INTO etage (nom, numero, superficie) VALUES ('RDC', 0, 500), ('R+1', 1, 500)")

mycursor.execute("INSERT INTO salle (nom, etage_id, capacite) VALUES ('Lounge', 1, 100), ('Studio Son', 1, 5), ('Broadcasting', 2, 50), ('Bocal Peda', 2, 4), ('Coworking', 2, 80), ('Studio Video', 2, 5)")

mydb.commit()

print("Données insérées")

mycursor.close()
mydb.close()
