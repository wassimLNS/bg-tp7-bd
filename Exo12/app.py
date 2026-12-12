import os
from flask import Flask, render_template, request, redirect
# Importation du connecteur flask_mysql  (vu dans le slide 94, le slide 95 et le slide 98)
from flaskext.mysql import MySQL

# Création de l'application Flask (vu dans le slide 86 et le slide 97)
app = Flask(__name__)

# Création de l'instance du connecteur Flask-MySQL (vu dans le slide 99)
mysql = MySQL()

# Configuration de la connexion au serveur MySQL (hôte local, port 3306, utilisateur, mot de passe et base db_persons) (vu dans le slide 55, le slide 58, le slide 72, le slide 81 et le slide 101)
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = os.environ.get("MYSQL_DATABASE_PASSWORD", "")
app.config['MYSQL_DATABASE_DB'] = 'db_persons'

# Initialisation du connecteur avec l'application Flask (vu dans le slide 100)
mysql.init_app(app)


# Route d'affichage du formulaire d'ajout (vu dans le slide 86 et le slide 107)
@app.route('/formAdd', methods=['GET'])
def formAdd():
    return render_template('formAdd.html')


# Route de traitement du formulaire en POST pour l'opération d'Insertion / CREATE (vu dans le slide 45, le slide 46, le slide 107 et le slide 112)
@app.route('/addPerson', methods=['POST'])
def doAddPerson():
    nom = request.form.get('valNom')
    prenom = request.form.get('valPrenom')
    points = request.form.get('valPoints')

    # Connexion au SGBD MySQL et création d'un curseur pour exécuter la requête SQL (vu dans le slide 103)
    conn = mysql.connect()
    cursor = conn.cursor()

    # Requête SQL d'insertion (LMD / INSERT) dans la table person (vu dans le slide 39, le slide 45, le slide 46 et le slide 107)
    cursor.execute(
        "INSERT INTO persons (nom, prenom, points) VALUES (%s, %s, %s)",
        (nom, prenom, points)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return redirect('/formAdd')


# Démarrage du serveur Flask sur le port 5000 en mode debug (vu dans le slide 86 et le slide 97)
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)