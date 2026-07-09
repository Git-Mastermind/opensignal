from flask import Flask, request, jsonify
import mysql.connector
import requests
from user_credentials import HOST, USER, PASSWORD, DATABASE
import pymysql
from pymysql.cursors import DictCursor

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



@app.route("/get-wifis", methods=["GET"])

def get_wifis():
    cursor = conn.cursor(DictCursor)

    cursor.execute("SELECT * FROM wifi_entries;")
    wifis_response = cursor.fetchall()
    return jsonify(wifis_response), 200

@app.route("/downvote", methods=["POST"])

def downvote():
    cursor = conn.cursor()
    name = request.args.get("name")
    id = request.args.get("id")

    cursor.execute("UPDATE wifi_entries SET downvotes = downvotes + 1 WHERE name = %s AND id = %s;", (name, id))
    conn.commit()

    return {"status":"updated downvotes"}, 200
    


if __name__ == "__main__":
    app.run(debug=True)
