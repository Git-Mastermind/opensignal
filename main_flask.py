from flask import Flask, request
import mysql.connector
import requests

connection = mysql.connector.connect(
        host="localhost",
        user="eshanjha",
        password="ILovebooks!@#123",
        database="wifi_db",
        port=3306
    )

app = Flask(__name__)

def remove_wifi(name, ssid):
    cursor = connection.cursor()

    cursor.execute("DELETE FROM wifi_entries WHERE name = %s AND ssid = %s;", (name, ssid))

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
    ssid = request.args.get("ssid")

    downvotes_request = cursor.execute(
        "SELECT downvotes FROM wifi_entries WHERE name = %s AND ssid = %s;",
        (name, ssid)
        )
    downvotes = downvotes_request[0]

    if downvotes == 6:
        remove_wifi(name, ssid)
    else:
        cursor.execute("UPDATE wifi_entries SET downvotes = %s + 1 WHERE name = %s AND ssid = %s;", (downvotes, name, ssid))
        







