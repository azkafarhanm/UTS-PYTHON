# SOAL NO 1
nama = input("Masukkan nama: ")
umur = int(input("Masukkan umur: "))
ipk = float(input("Masukkan IPK: "))

print("\nDATA MAHASISWA ")
print("Nama :", nama)
print("Umur :", umur)
print("IPK  :", ipk)

# SOAL NO 2 
total_telur = 0
hari = 1

while hari <= 7:
    print("\nHari ke-", hari)
    
    nama = input("Nama kandang: ")
    jumlah_ayam = int(input("Jumlah ayam: "))
    telur = int(input("Jumlah telur hari ini: "))
    
    rata_rata = telur / jumlah_ayam
    
    
    if rata_rata >= 0.8:
        kategori = "Produktif Tinggi"
    elif rata_rata >= 0.5:
        kategori = "Produktif Sedang"
    else:
        kategori = "Produktif Rendah"
    
    print("Rata-rata telur:", round(rata_rata, 2))
    print("Kategori:", kategori)
    
    total_telur = total_telur + telur
    hari = hari + 1


print("\n LAPORAN ")
print("Total telur selama 7 hari:", total_telur)