# 1. Function untuk mereverse setiap kata dalam kalimat
def reverse_per_kata(kalimat):
    """
    Fungsi ini membalikkan (reverse) huruf-huruf pada setiap kata 
    di dalam sebuah kalimat tanpa mengubah urutan posisinya.
    """
    # Memisahkan kalimat menjadi list kata-kata berdasarkan spasi
    kata_kata = kalimat.split()
    
    hasil_reverse = []
    for kata in kata_kata:
        # Membalikkan string menggunakan teknik slicing [::-1]
        kata_dibalik = kata[::-1]
        hasil_reverse.append(kata_dibalik)
        
    # Menggabungkan kembali list kata menjadi satu string kalimat dengan spasi
    return " ".join(hasil_reverse)


# 2. Function untuk mengurutkan kata berdasarkan indeks list
def urutkan_kalimat(kalimat, urutan):
    """
    Fungsi ini menyusun ulang kata-kata dalam kalimat berdasarkan 
    daftar urutan (indeks dimulai dari 1).
    """
    kata_kata = kalimat.split()
    hasil_urut = []
    
    for indeks in urutan:
        # Karena indeks yang diminta mulai dari 1, kita kurangi 1 
        # agar sesuai dengan indeks list di Python (mulai dari 0)
        indeks_asli = indeks - 1
        
        # Mencegah error jika angka urutan melebihi jumlah kata
        if 0 <= indeks_asli < len(kata_kata):
            hasil_urut.append(kata_kata[indeks_asli])
            
    return " ".join(hasil_urut)


# 3. Function untuk mengganti huruf vokal dengan simbol tertentu
def ganti_vokal(kalimat, opsi):
    """
    Fungsi ini mengganti huruf vokal dengan simbol/angka tertentu.
    Jika opsi = 1: hanya huruf vokal kecil yang diubah.
    Jika opsi = 2: hanya huruf vokal kapital yang diubah.
    """
    hasil = ""
    
    for huruf in kalimat:
        if opsi == 1:
            # Ganti huruf vokal KECIL saja
            if huruf == 'a': hasil += '4'
            elif huruf == 'i': hasil += '1'
            elif huruf == 'u': hasil += '|_|'
            elif huruf == 'e': hasil += '3'
            elif huruf == 'o': hasil += '0'
            else: hasil += huruf
                
        elif opsi == 2:
            # Ganti huruf vokal KAPITAL saja
            if huruf == 'A': hasil += '4'
            elif huruf == 'I': hasil += '1'
            elif huruf == 'U': hasil += '|_|'
            elif huruf == 'E': hasil += '3'
            elif huruf == 'O': hasil += '0'
            else: hasil += huruf
        
        else:
            # Jika opsi tidak valid, kembalikan huruf asli
            hasil += huruf
            
    return hasil


# ==========================================
# BAGIAN UJI PROGRAM (HARDCODED)
# Sesuai dengan Contoh Uji Program di soal
# ==========================================

print("--- Uji Fungsi 1: reverse_per_kata ---")
print(reverse_per_kata("AKU CINTA KAMU"))
# Output yang diharapkan: "UKA ATNIC UMAK"

print("\n--- Uji Fungsi 2: urutkan_kalimat ---")
print(urutkan_kalimat("HARI INI SEDANG BELAJAR PYTHON", [5, 1, 4, 3, 2]))
# Output yang diharapkan: "PYTHON HARI BELAJAR SEDANG INI"

print("\n--- Uji Fungsi 3: ganti_vokal ---")
print(ganti_vokal("Aku Cinta Kamu", 1))
# Output yang diharapkan: "Ak|_| C1nt4 K4m|_|"

print(ganti_vokal("Aku Cinta Kamu", 2))
# Output yang diharapkan: "4ku Cinta Kamu"