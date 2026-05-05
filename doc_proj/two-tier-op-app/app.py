import os
import time
from flask import Flask, jsonify, render_template, request, redirect
from flask_mysqldb import MySQL

app = Flask(__name__)

# DB config
app.config['MYSQL_HOST'] = os.environ.get('MYSQL_HOST', 'mysql')
app.config['MYSQL_USER'] = os.environ.get('MYSQL_USER', 'root')
app.config['MYSQL_PASSWORD'] = os.environ.get('MYSQL_PASSWORD', 'root')
app.config['MYSQL_DB'] = os.environ.get('MYSQL_DB', 'devops')

mysql = MySQL(app)

# Init DB
def init_db():
    for _ in range(10):
        try:
            with app.app_context():
                cur = mysql.connection.cursor()
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS pirates (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name VARCHAR(100),
                        bounty VARCHAR(50),
                        image VARCHAR(255)
                    )
                """)
                mysql.connection.commit()

                # seed
                cur.execute("SELECT COUNT(*) FROM pirates")
                if cur.fetchone()[0] == 0:
                    cur.executemany("""
                        INSERT INTO pirates (name, bounty, image)
                        VALUES (%s, %s, %s)
                    """, [
                        ("Luffy", "3,000,000,000", "/static/images/luffy.png"),
                        ("Zoro", "1,111,000,000", "/static/images/zoro.png"),
                        ("Sanji", "1,032,000,000", "/static/images/sanji.png"),
                    ])
                    mysql.connection.commit()

                cur.close()
                break
        except Exception as e:
            print("Retry DB...", e)
            time.sleep(3)

# Home page
@app.route("/")
def home():
    cur = mysql.connection.cursor()
    cur.execute("SELECT name, bounty, image FROM pirates")
    data = cur.fetchall()
    cur.close()

    pirates = [{"name": r[0], "bounty": r[1], "image": r[2]} for r in data]
    return render_template("index.html", pirates=pirates)

# Add pirate
@app.route("/add", methods=["POST"])
def add():
    name = request.form.get("name")
    bounty = request.form.get("bounty")
    image = request.form.get("image")

    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO pirates (name, bounty, image) VALUES (%s, %s, %s)",
                (name, bounty, image))
    mysql.connection.commit()
    cur.close()

    return redirect("/")

# API
@app.route("/api/pirates")
def api():
    cur = mysql.connection.cursor()
    cur.execute("SELECT name, bounty FROM pirates")
    data = cur.fetchall()
    cur.close()

    return jsonify(data)

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
