import os
from flask import Flask, render_template, request, redirect
from flaskext.mysql import MySQL

app = Flask(__name__)
mysql = MySQL()

app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = os.environ.get("MYSQL_DATABASE_PASSWORD", "")
app.config['MYSQL_DATABASE_DB'] = 'db_persons'

mysql.init_app(app)


@app.route('/formAdd', methods=['GET'])
def formAdd():
    return render_template('formAdd.html')


@app.route('/addPerson', methods=['POST'])
def doAddPerson():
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


@app.route('/formUpdate', methods=['GET'])
def formUpdate():
    return render_template('formUpdate.html')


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
        (nom, prenom, points, person_id)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/formUpdate')


# Route GET affichant le formulaire de suppression (vu dans le slide 86 et le slide 111)
@app.route('/formDelete', methods=['GET'])
def formDelete():
    # Rendu du template HTML de suppression (vu dans le slide 86 et le slide 103)
    return render_template('formDelete.html')


# Route POST exécutant l'opération de Suppression / DELETE sur la table person (vu dans le slide 43, le slide 45, le slide 46 et le slide 112)
@app.route('/deletePerson', methods=['POST'])
def deletePerson():
    # Récupération de l'id de la ligne à supprimer (vu dans le slide 20, le slide 46 et le slide 88)
    person_id = request.form.get('valId')

    conn = mysql.connect()
    cursor = conn.cursor()

    # Requête SQL DELETE ciblant la ligne par son id (LMD) (vu dans le slide 45 et le slide 46)
    cursor.execute("DELETE FROM persons WHERE id = %s", (person_id,))

    # Validation de la transaction pour rendre la suppression permanente (vu dans le slide 12 et le slide 89)
    conn.commit()

    cursor.close()
    conn.close()

    return redirect('/formDelete')


# Lancement du serveur Flask sur le port 5000 (vu dans le slide 86 et le slide 97)
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)