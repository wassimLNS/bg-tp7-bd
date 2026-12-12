import os
# Mini-application Web dynamique et persistante regroupant les opérations CRUD (CREATE, READ, UPDATE, DELETE) avec Flask et MySQL (vu dans le slide 12, le slide 84, le slide 86, le slide 92 et le slide 112)
import json
from flask import Flask, render_template, request, redirect
from flaskext.mysql import MySQL

app = Flask(__name__)
mysql = MySQL()

# Configuration de la connexion au serveur MySQL (localhost, port 3306, root, pass_root, base db_persons) (vu dans le slide 55, le slide 58, le slide 81 et le slide 101)
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = os.environ.get("MYSQL_DATABASE_PASSWORD", "")
app.config['MYSQL_DATABASE_DB'] = 'db_persons'

mysql.init_app(app)


# Fonction utilitaire de lecture (LMD / SELECT / READ) des enregistrements de la table person (vu dans le slide 41, le slide 46, le slide 103 et le slide 112)
def get_all_persons():
    # Connexion au SGBD et création du curseur (vu dans le slide 103)
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nom, prenom, points FROM persons")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


# Route d'accueil / affichant la liste et le total des points (READ) (vu dans le slide 90, le slide 103, le slide 104 et le slide 112)
@app.route('/', methods=['GET'])
def index():
    data = get_all_persons()
    total_points = sum(row[3] for row in data if row[3] is not None)
    return render_template('index.html', data=data, total_points=total_points)


@app.route('/formAdd', methods=['GET'])
def formAdd():
    # Affichage du formulaire d'ajout (vu dans le slide 86 et le slide 107)
    return render_template('formAdd.html')


# Route POST d'insertion (CREATE) dans la table person (vu dans le slide 45, le slide 46, le slide 107 et le slide 112)
@app.route('/addPerson', methods=['POST'])
def doAddPerson():
    nom = request.form.get('valNom')
    prenom = request.form.get('valPrenom')
    points = request.form.get('valPoints')

    conn = mysql.connect()
    cursor = conn.cursor()

    # Calcul du prochain identifiant unique (clé primaire) (vu dans le slide 20 et le slide 21)
    cursor.execute("SELECT MAX(id) FROM persons")
    max_id = cursor.fetchone()[0]
    new_ID = 1 if max_id is None else max_id + 1

    # Exécution de la requête INSERT puis validation avec commit() (vu dans le slide 12, le slide 46 et le slide 89)
    cursor.execute(
        "INSERT INTO persons (id, nom, prenom, points) VALUES (%s, %s, %s, %s)",
        (new_ID, nom, prenom, float(points))
    )
    conn.commit()
    cursor.close()
    conn.close()

    return redirect('/')


@app.route('/formUpdate', methods=['GET'])
def formUpdate():
    return render_template('formUpdate.html')


# Route POST de mise à jour (UPDATE) d'une ligne selon son id (vu dans le slide 44, le slide 45, le slide 46 et le slide 112)
@app.route('/updatePerson', methods=['POST'])
def doUpdatePerson():
    person_id = request.form.get('valId')
    nom = request.form.get('valNom')
    prenom = request.form.get('valPrenom')
    points = request.form.get('valPoints')

    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE persons SET nom = %s, prenom = %s, points = %s WHERE id = %s",
        (nom, prenom, float(points), int(person_id))
    )
    conn.commit()
    cursor.close()
    conn.close()

    return redirect('/')


@app.route('/formDelete', methods=['GET'])
def formDelete():
    # Affichage du formulaire de suppression (vu dans le slide 86 et le slide 103)
    return render_template('formDelete.html')


# Route POST de suppression (DELETE) d'une ligne selon son id (vu dans le slide 43, le slide 45, le slide 46 et le slide 112)
@app.route('/deletePerson', methods=['POST'])
def deletePerson():
    person_id = request.form.get('valId')

    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM persons WHERE id = %s", (int(person_id),))
    conn.commit()
    cursor.close()
    conn.close()

    return redirect('/')


# Route GET exposant les données de la table person au format JSON (vu dans le slide 86 et le slide 103)
@app.route('/dataJson', methods=['GET'])
def dataJson():
    rows = get_all_persons()
    persons_list = [
        {"id": r[0], "nom": r[1], "prenom": r[2], "points": r[3]}
        for r in rows
    ]
    formatted_json = json.dumps(persons_list, indent=2, ensure_ascii=False)
    return render_template('dataJson.html', json_data=formatted_json)


# Démarrage du serveur Flask sur le port 5000 (vu dans le slide 86 et le slide 97)
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)