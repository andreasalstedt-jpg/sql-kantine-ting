from flask import Flask, render_template, request, redirect
from data import varer, meny
import mysql.connector


app = Flask(__name__)

def get_conn():
    return mysql.connector.connect(
        host="localhost",
        user="andreas",
        password="Andri1411!",
        database="login"
    )

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        navn = request.form["navn"]
        brukernavn = request.form["brukernavn"]
        passord = request.form["passord"]

        conn = get_conn()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO kunder (navn, brukernavn, passord) VALUES (%s, %s, %s)",
            (navn, brukernavn, passord)
        )
        conn.commit()
        cur.close()
        conn.close()

        return redirect("/login")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    feil = None
    if request.method == "POST":
        brukernavn = request.form["brukernavn"]
        passord = request.form["passord"]

        conn = get_conn()
        cur = conn.cursor()
        cur.execute(
            "SELECT navn FROM kunder WHERE brukernavn=%s AND passord=%s",
            (brukernavn, passord)
        )
        user = cur.fetchone()
        cur.close()
        conn.close()

        if user:
            return render_template("welcome.html", name=user[0])
        else:
            feil = "Feil brukernavn eller passord"

    return render_template("login.html", feil=feil)

    
@app.route('/')
def hjem():
    return render_template("index.html")

@app.route('/meny')
def vis_meny():
    return render_template("meny.html", liste = meny)

@app.route('/varer')
def vis_varer():
    return render_template("varer.html", liste = varer)

@app.route('/kontaktinfo')
def kontakt():
    return render_template("kontakt.html")


if __name__ == "__main__":
    app.run()

