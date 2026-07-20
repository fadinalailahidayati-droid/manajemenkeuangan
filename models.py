import json
import os

# ================= USER =================

class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def to_dict(self):
        return {
            "username": self.username,
            "password": self.password
        }


# ================= TRANSAKSI =================

class Transaksi:
    
    def __init__(self, tanggal, jenis, nominal, kategori, catatan):
        self.tanggal = tanggal
        self.jenis = jenis
        self.nominal = int(nominal)
        self.kategori = kategori
        self.catatan = catatan

    def to_dict(self):
        return {
            "tanggal": self.tanggal,
            "jenis": self.jenis,
            "nominal": self.nominal,
            "kategori": self.kategori,
            "catatan": self.catatan
        }


# ================= MANAJEMEN KEUANGAN =================

class ManajemenKeuangan:

    def __init__(self):
        self.user_file = "users.json"
        self.transaksi_file = "data.json"

    # ---------- USER ----------

    def baca_user(self):

        if not os.path.exists(self.user_file):
            return []

        with open(self.user_file, "r") as f:
            return json.load(f)

    def simpan_user(self, users):

        with open(self.user_file, "w") as f:
            json.dump(users, f, indent=4)

    def register(self, user):

        users = self.baca_user()

        for u in users:
            if u["username"] == user.username:
                return False

        users.append(user.to_dict())

        self.simpan_user(users)

        return True

    def login(self, username, password):

        users = self.baca_user()

        for user in users:

            if user["username"] == username and user["password"] == password:
                return True

        return False

    # ---------- TRANSAKSI ----------

    def baca_data(self):

        if not os.path.exists(self.transaksi_file):
            return []

        with open(self.transaksi_file, "r") as f:
            return json.load(f)

    def simpan_data(self, data):

        with open(self.transaksi_file, "w") as f:
            json.dump(data, f, indent=4)

    def tambah_transaksi(self, transaksi):

        data = self.baca_data()

        data.append(transaksi.to_dict())

        self.simpan_data(data)

    def hitung_saldo(self):

        data = self.baca_data()

        pemasukan = 0
        pengeluaran = 0

        for item in data:

            if item["jenis"] == "Pemasukan":
                pemasukan += item["nominal"]

            else:
                pengeluaran += item["nominal"]

        saldo = pemasukan - pengeluaran

        return pemasukan, pengeluaran, saldo