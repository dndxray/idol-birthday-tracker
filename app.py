from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
from db import get_connection
from datetime import datetime

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/artists", methods=["GET"])
def get_artists():

    country = request.args.get("country")

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    if country:

        cursor.execute("""
            SELECT *
            FROM artists
            WHERE country = %s
            ORDER BY name
        """, (country,))

    else:

        cursor.execute("""
            SELECT *
            FROM artists
            ORDER BY name
        """)

    artists = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(artists)


@app.route("/artists/today", methods=["GET"])
def artists_today():

    today = datetime.today()

    month = today.month
    day = today.day

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT *
        FROM artists
        WHERE MONTH(birth_date) = %s
        AND DAY(birth_date) = %s
    """, (month, day))

    artists = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(artists)

@app.route("/subscribe", methods=["POST"])
def subscribe():

    data = request.get_json()

    email = data.get("email")
    country = data.get("country")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO subscribers
        (email, country)
        VALUES (%s, %s)
    """, (email, country))

    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({
        "message": "Subscription successful"
    })


if __name__ == "__main__":
    app.run(debug=True)