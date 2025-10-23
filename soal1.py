class karyawan :

    def __init__(self, nama, jabatan, gaji:int):
        self.nama = nama
        self.jabatan = jabatan
        self.gaji = gaji

    def tampilkan_info(self) :
        return f"Nama : { self.nama}\njabatan = {self.jabatan}\ngaji = {self.gaji}"

    def naikan_gaji(self, tambah:int) :
            self.gaji = tambah

try :
    nama = input("Isikan Nama : ")
    jabatan = input("Isikan jabatan : ")
    gaji = int(input("Isikan gaji : "))

    karyawan1 = karyawan(nama = nama, gaji = gaji, jabatan = jabatan)

    print(karyawan1.tampilkan_info())
    print("GAJI AWAL")
    print(karyawan1.gaji)
    print("GAJI SETELAH DITAMBAHKAN")
    karyawan1.naikan_gaji(2000000)
    print(karyawan1.gaji)
except ValueError :
    print("Nilai gaji harus berupa angka")


