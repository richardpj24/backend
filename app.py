from flask import Flask, render_template, jsonify
import mysql.connector
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
@app.route("/test", methods = ["GET"])
def test():
    return "<h1> hello </h1>"

@app.route("/test/json", methods = ["GET"])
def test_json():
    user = {"name": "RICHARD", "role": "Software Engineer"}
    return jsonify(user)

@app.route("/", methods = ["GET"])
def home():
    return render_template("index.html", name="RICHARD 123")



@app.route("/get-data", methods = ["GET"])
def get_data():
    db = mysql.connector.connect(
        host="localhost",
        user= "root",
        password= "admin",
        database= "flask_app"
    )


    cursor = db.cursor()
    cursor.execute("SELECT * FROM users_auth")

    data = cursor.fetchall()

    return jsonify(data)




if __name__ == "__main__":
    app.run(debug=True)