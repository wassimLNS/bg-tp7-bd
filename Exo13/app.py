import os
from flask import Flask, render_template, request, redirect
from flaskext.mysql import MySQL

# Instanciation de l'application Flask et du connecteur MySQL (vu dans le slide 97, le slide 99 et le slide 100)
app = Flask(__name__)
mysql = MySQL()

# Paramètres de connexion au serveur MySQL (port 3306, localhost, base db_persons) (vu dans le slide 55, le slide 58, le slide 81 et le slide 101)
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = os.environ.get("MYSQL_DATABASE_PASSWORD", "")
app.config['MYSQL_DATABASE_DB'] = 'db_persons'

mysql.init_app(app)


@app.route('/formAdd', methods=['GET'])
def formAdd():
    # Affichage du formulaire d'insertion (vu dans le slide 86 et le slide 107)
    return render_template('formAdd.html')


@app.route('/addPerson', methods=['POST'])
def doAddPerson():
    # Lecture des champs du formulaire et insertion SQL (LMD / CREATE) (vu dans le slide 45, le slide 46, le slide 107 et le slide 112)
    nom = request.form.get('valNom')
    prenom = request.form.get('valPrenom')
    points = request.form.get('valPoints')
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO persons (nom, prenom, points) VALUES (%s, %s, %s)",
        (nom, prenom, points)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/formAdd')


# Route GET affichant le formulaire de mise à jour d'une ligne existante (vu dans le slide 86 et le slide 111)
@app.route('/formUpdate', methods=['GET'])
def formUpdate():
    return render_template('formUpdate.html')


# Route POST exécutant l'opération de Mise à jour / UPDATE sur la table person (vu dans le slide 44, le slide 45, le slide 46 et le slide 112)
@app.route('/updatePerson', methods=['POST'])
def doUpdatePerson():
    person_id = request.form.get('valId')
    nom = request.form.get('valNom')
    prenom = request.form.get('valPrenom')
    points = request.form.get('valPoints')

    conn = mysql.connect()
    cursor = conn.cursor()

    # Requête SQL UPDATE filtrée par l'id (LMD) (vu dans le slide 45 et le slide 46)
    cursor.execute(
        "UPDATE persons SET nom = %s, prenom = %s, points = %s WHERE id = %s",
        (nom, prenom, points, person_id)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return redirect('/formUpdate')


# Lancement du serveur Web Flask sur le port 5000 (vu dans le slide 86 et le slide 97)
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)