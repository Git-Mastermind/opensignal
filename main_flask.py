from flask import Flask, request
import mysql.connector
import requests
from user_credentials import HOST, USER, PASSWORD, DATABASE
import pymysql

conn = pymysql.connect(
    host=HOST,
    user=USER,
    password=PASSWORD,
    database=DATABASE
)

app = Flask(__name__)

@app.route("/new-entry", methods = ["POST"])

def new_wifi_entry():
    cursor = conn.cursor()
    name = request.args.get("name")
    password = request.args.get("password")

    cursor.execute("INSERT INTO wifi_entries (name, password, downvotes) VALUES (%s, %s, %s);", (name, password, 0))
    conn.commit()

    return {"status":"created"}, 201

if __name__ == "__main__":
    app.run(debug=True)

@app.route("/get-wifis", methods=["GET"])

def get_wifis():
    cursor = conn.cursor(dictionary=True)

    dictionary_response = cursor.execute("SELECT * FROM wifi_entries;")
    return dictionary_response
