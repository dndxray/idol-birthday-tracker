import mysql.connector
import pandas as pd

conn = mysql.connector.connect(
    host="127.0.0.1",
    port=3307,
    user="root",
    password="1234",
    database="idol_birthday_tracker"
)

cursor = conn.cursor()

df = pd.read_csv("artists.csv")

for _, row in df.iterrows():

    cursor.execute("""
        INSERT INTO artists
        (name, birth_date, country)
        VALUES (%s, %s, %s)
    """, (
        row["name"],
        row["birth_date"],
        row["country"]
    ))

conn.commit()

print(f"{len(df)} artist berhasil diimport")

cursor.close()
conn.close()