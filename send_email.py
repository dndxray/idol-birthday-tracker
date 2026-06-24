import os
import smtplib

from datetime import datetime
from dotenv import load_dotenv
from email.mime.text import MIMEText

from db import get_connection

load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")


def send_birthday_notifications():

    today = datetime.today()

    # month = today.month
    # day = today.day

    month = 12 # demo aja
    day = 18

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT *
        FROM artists
        WHERE MONTH(birth_date) = %s
        AND DAY(birth_date) = %s
    """, (month, day))

    artists = cursor.fetchall()

    if not artists:
        print("No birthdays today")
        cursor.close()
        conn.close()
        return

    for artist in artists:

        cursor.execute("""
            SELECT email
            FROM subscribers
            WHERE country = %s
        """, (artist["country"],))

        subscribers = cursor.fetchall()

        for subscriber in subscribers:

            msg = MIMEText(f"""
Happy Birthday Alert! 🎉

Today is {artist['name']}'s birthday.

Country: {artist['country']}
Birth Date: {artist['birth_date']}
""")

            msg["Subject"] = f"{artist['name']} Birthday Today 🎂"
            msg["From"] = EMAIL_ADDRESS
            msg["To"] = subscriber["email"]

            server = smtplib.SMTP(
                "smtp.gmail.com",
                587
            )

            server.starttls()

            server.login(
                EMAIL_ADDRESS,
                EMAIL_PASSWORD
            )

            server.send_message(msg)

            server.quit()

            print(
                f"Email sent to {subscriber['email']}"
            )

    cursor.close()
    conn.close()


if __name__ == "__main__":
    send_birthday_notifications()