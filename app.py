from flask import Flask, render_template, request, redirect, session

from models import *

app = Flask(__name__)
app.secret_key = "12345"

keuangan = ManajemenKeuangan()


# ================= LOGIN =================

@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if keuangan.login(username, password):

            session["login"] = username

            return redirect("/dashboard")

        else:

            return render_template(
                "login.html",
                pesan="Username atau Password salah!"
            )

    return render_template("login.html")


# ================= REGISTER =================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        user = User(username, password)

        berhasil = keuangan.register(user)

        if berhasil:
            return redirect("/")

        else:
            return render_template(
                "register.html",
                pesan="Username sudah digunakan!"
            )

    return render_template("register.html")


# ================= DASHBOARD =================

@app.route("/dashboard")
def dashboard():

    if "login" not in session:
        return redirect("/")

    username = session["login"]

    transaksi = keuangan.baca_data(username)

    pemasukan, pengeluaran, saldo = keuangan.hitung_saldo(username)

    return render_template(
        "dashboard.html",
        transaksi=transaksi,
        pemasukan=pemasukan,
        pengeluaran=pengeluaran,
        saldo=saldo
    )


# ================= TAMBAH TRANSAKSI =================

@app.route("/tambah", methods=["GET", "POST"])
def tambah():

    if "login" not in session:
        return redirect("/")

    if request.method == "POST":

        transaksi = Transaksi(
            request.form["tanggal"],
            request.form["jenis"],
            request.form["nominal"].replace(".", ""),
            request.form["kategori"],
            request.form["catatan"]
)

        username = session["login"]

        keuangan.tambah_transaksi(username, transaksi)

        return redirect("/dashboard")

    return render_template("transaksi.html")


# ================= LOGOUT =================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)