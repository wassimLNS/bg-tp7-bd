import os
from flask import Flask, render_template, request, redirect
from flaskext.mysql import MySQL

app = Flask(__name__)

app.config["MYSQL_DATABASE_HOST"] = "localhost"
app.config["MYSQL_DATABASE_PORT"] = 3306
app.config["MYSQL_DATABASE_USER"] = "root"
app.config["MYSQL_DATABASE_PASSWORD"] = os.environ.get("MYSQL_DATABASE_PASSWORD", "")
app.config["MYSQL_DATABASE_DB"] = "db_persons"

mysql = MySQL()
mysql.init_app(app)


@app.route("/", methods=["GET"])
def index():
    conn = mysql.connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM persons")
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("index.html", data=data)






@app.route("/formAdd", methods=["GET"])
def formAdd():
    return render_template("formAdd.html")


@app.route("/addPerson", methods=["POST"])
def doAddPerson():
    nom = request.form.get("valNom")
    prenom = request.form.get("valPrenom")
    points = request.form.get("valPoints")

    conn = mysql.connect()
    cursor = conn.cursor()

    cursor.execute("SELECT MAX(id) FROM persons")
    max_id = cursor.fetchone()[0]
    new_ID = 1 if max_id is None else max_id + 1

    cursor.execute(
        "INSERT INTO persons (id, nom, prenom, points) VALUES (%s, %s, %s, %s)",
        (new_ID, nom, prenom, float(points)),
    )
    conn.commit()

    cursor.close()
    conn.close()

    return redirect("/formAdd")
@app.route("/formUpdate", methods=["GET"])
def formUpdate():
    return render_template("formUpdate.html")


@app.route("/updatePerson", methods=["POST"])
def doUpdatePerson():
    person_id = request.form.get("valId")
    nom = request.form.get("valNom")
    prenom = request.form.get("valPrenom")
    points = request.form.get("valPoints")

    conn = mysql.connect()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE persons SET nom = %s, prenom = %s, points = %s WHERE id = %s",
        (nom, prenom, float(points), int(person_id)),
    )
    conn.commit()

    cursor.close()
    conn.close()

    return redirect("/formUpdate")

@app.route("/formDelete", methods=["GET"])
def formDelete():
    # Affiche le formulaire HTML de suppression d'une personne
    return render_template("formDelete.html")


@app.route("/deletePerson", methods=["POST"])
def deletePerson():
    person_id = request.form.get("valId")

    conn = mysql.connect()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM person WHERE id = %s", (int(person_id),))
    conn.commit()

    cursor.close()
    conn.close()

    return redirect("/formDelete")



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)