#1kategori umur
umur = int(input("Masukkan umur: "))
if umur >= 0 and umur <= 12:
    print("Anak-anak")
elif umur <= 17:
    print("Remaja")
elif umur <= 59:
    print("Dewasa")
else:
    print("Lansia")

#2tiket
tiket1 = int(input("Isikan Umur Tiket 1: "))
tiket2 = int(input("Isikan Umur Tiket 2: "))
tiket3 = int(input("Isikan Umur Tiket 3: "))

def harga(umur):
    if umur <= 12:
        return 10000
    elif umur <= 17:
        return 15000
    elif umur <= 59:
        return 25000
    else:
        return 0

total = harga(tiket1) + harga(tiket2) + harga(tiket3)

print("Total harga tiket:", total)

#3Diskon Restoran
umur = int(input("Masukkan umur: "))
harga = int(input("Masukkan harga makanan: "))

if umur <= 12:
    diskon = 0.5
elif umur >= 60:
    diskon = 0.3
else:
    diskon = 0

total = harga - (harga * diskon)

print("Total bayar:", total)

#4Beasiswa
nilai = int(input("Masukkan nilai rapor: "))
penghasilan = int(input("Masukkan penghasilan orang tua: "))

if nilai >= 90 and penghasilan < 5000000:
    print("Beasiswa Penuh")
elif nilai >= 85 and penghasilan < 8000000:
    print("Beasiswa 50%")
else:
    print("Tidak mendapatkan beasiswa")

#5Akses Film
umur = int(input("Masukkan umur: "))
kategori = input("Masukkan kategori film (semua/remaja/dewasa): ")

if kategori == "semua":
    print("Boleh menonton")
elif kategori == "remaja":
    if umur >= 13:
        print("Boleh menonton")
    else:
        print("Tidak boleh menonton")
elif kategori == "dewasa":
    if umur >= 18:
        print("Boleh menonton")
    else:
        print("Tidak boleh menonton")

#6Akses Film
umur = int(input("Masukkan umur: "))
kategori = input("Masukkan kategori film (semua/remaja/dewasa): ")

if kategori == "semua":
    print("Boleh menonton")
elif kategori == "remaja":
    if umur >= 13:
        print("Boleh menonton")
    else:
        print("Tidak boleh menonton")
elif kategori == "dewasa":
    if umur >= 18:
        print("Boleh menonton")
    else:
        print("Tidak boleh menonton")

#7Parkir
jenis = input("Masukkan jenis kendaraan (mobil/motor): ")
jam = int(input("Masukkan lama parkir (jam): "))

if jenis == "mobil":
    tarif = 5000
elif jenis == "motor":
    tarif = 2000

total = tarif * jam

if jam > 5:
    total += 10000

print("Total biaya parkir:", total)

#8Tarif Transportasi
jarak = int(input("Masukkan jarak (km): "))

if jarak <= 5:
    tarif = 5000
elif jarak <= 10:
    tarif = 4000
else:
    tarif = 3000

total = tarif * jarak

print("Total tarif:", total)

#9Seleksi Programmer
coding = int(input("Nilai coding: "))
interview = input("Nilai interview (A/B/C/...): ")

# Coding
if coding > 80:
    hasil_coding = "LOLOS"
elif coding >= 60:
    hasil_coding = "DIPERTIMBANGKAN"
else:
    hasil_coding = "GAGAL"

#Interview
if interview == "A" or interview == "B":
    hasil_interview = "LOLOS"
else:
    hasil_interview = "GAGAL"

# Final
if (hasil_coding == "LOLOS" or hasil_coding == "DIPERTIMBANGKAN") and hasil_interview == "LOLOS":
    print("Selamat Kamu Berhasil Menjadi Calon Programmer")
else:
    print("Maaf Kamu Belum Berhasil Menjadi Calon Programmer")

#10Nomor Punggung Bola
nomor = int(input("Masukkan nomor punggung: "))

if nomor % 2 == 0:
    print("Target Attacker")
    if nomor >= 50 and nomor <= 100:
        print("Berhak menjadi Captain Team")

else:
    print("Defender")
    
    if nomor > 90:
        print("Playmaker")
        
    if nomor % 3 == 0 and nomor % 5 == 0:
        print("Keeper")