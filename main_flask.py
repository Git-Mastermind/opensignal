from flask import Flask, request
import mysql.connector

connection = mysql.connector.connect(
        host="localhost",
        user="eshanjha",
        password="ILovebooks!@#123",
        database="wifi_db",
        port=3306
    )

app = Flask(__name__)

@app.route("/new-wifi-entry")

def new_wifi_entry():
    cursor = connection.cursor()
    name = request.args.get("name")
    ssid = request.args.get("ssid")
    password = request.args.get("password")

    cursor.execute(
        "INSERT INTO wifi_entries VALUES (%s, %s, %s);",
        (name, ssid, password)
    )

@app.route("/downvote")

def downvote():
    cursor = connection.cursor(dictionary=True)
    name = request.args.get("name")
    ssid = request.args.geT("ssid")

    downvotes_request = cursor.execute(
        "SELECT downvotes FROM wifi_entries WHERE name = %s AND ssid = %s;",
        (name, ssid)
        )
    downvotes = downvotes_request[0]

    if downvotes



