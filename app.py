import os
import sqlite3
import subprocess
from flask import Flask, request, send_file

app = Flask(__name__)

@app.route("/user")
def get_user():
    name = request.args.get("name", "")
    conn = sqlite3.connect("practice.db")
    rows = conn.execute("SELECT * FROM users WHERE name = '" + name + "'").fetchall()
    return str(rows)

@app.route("/ping")
def ping():
    host = request.args.get("host", "")
    return subprocess.check_output("ping -c 1 " + host, shell=True)

@app.route("/file")
def read_file():
    path = request.args.get("path", "")
    return send_file(os.path.join("/srv/files", path))

if __name__ == "__main__":
    app.run(debug=True)
