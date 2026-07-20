from database import supabase

# ================= USER =================

class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password


# ================= TRANSAKSI =================

class Transaksi:
    def __init__(self, tanggal, jenis, nominal, kategori, catatan):
        self.tanggal = tanggal
        self.jenis = jenis
        self.nominal = int(nominal)
        self.kategori = kategori
        self.catatan = catatan


# ================= MANAJEMEN KEUANGAN =================

class ManajemenKeuangan:

    # ---------- REGISTER ----------
    def register(self, user):

        # Cek apakah username sudah ada
        cek = supabase.table("users") \
            .select("*") \
            .eq("username", user.username) \
            .execute()

        if len(cek.data) > 0:
            return False

        # Simpan user baru
        supabase.table("users").insert({
            "username": user.username,
            "password": user.password
        }).execute()

        return True


    # ---------- LOGIN ----------
    def login(self, username, password):

        hasil = supabase.table("users") \
            .select("*") \
            .eq("username", username) \
            .eq("password", password) \
            .execute()

        return len(hasil.data) > 0


    # ---------- BACA DATA ----------
    def baca_data(self, username):

        hasil = supabase.table("transaksi") \
            .select("*") \
            .eq("username", username) \
            .execute()

        return hasil.data


    # ---------- TAMBAH TRANSAKSI ----------
    def tambah_transaksi(self, username, transaksi):

        supabase.table("transaksi").insert({
            "username": username,
            "tanggal": transaksi.tanggal,
            "jenis": transaksi.jenis,
            "nominal": transaksi.nominal,
            "kategori": transaksi.kategori,
            "catatan": transaksi.catatan
    }).execute()

    # ---------- HITUNG SALDO ----------
    def hitung_saldo(self, username):

        data = self.baca_data(username)

        pemasukan = 0
        pengeluaran = 0

        for item in data:

            if item["jenis"] == "Pemasukan":
                pemasukan += int(item["nominal"])
            else:
                pengeluaran += int(item["nominal"])

        saldo = pemasukan - pengeluaran

        return pemasukan, pengeluaran, saldo
