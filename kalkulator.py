# Fungsi untuk menjumlahkan dua angka
def penjumlahan(a, b):
    return a + b  # Mengembalikan hasil a + b

# Fungsi untuk mengurangkan dua angka
def pengurangan(a, b):
    return a - b  # Mengembalikan hasil a - b

# Fungsi untuk mengalikan dua angka
def perkalian(a, b):
    return a * b  # Mengembalikan hasil a × b

# Fungsi untuk membagi dua angka
def pembagian(a, b):
    if b != 0:  # Cek apakah pembagi tidak sama dengan 0
        return a / b  # Jika tidak 0, kembalikan hasil a ÷ b
    else:
        return "pembagian tidak bisa menggunakan 0"  # Jika 0, tampilkan pesan error

# Program utama dimulai di sini
print("---kalkulator sederhana---")  # Menampilkan judul kalkulator
print("--------------------------")  # Menampilkan garis pembatas

# Loop tak terbatas - program akan terus berjalan sampai user memilih keluar
while True:
    # Menampilkan menu pilihan operasi
    print("Pilih operasi:")
    print("1. penjumlahan")
    print("2. pengurangan")
    print("3. perkalian")
    print("4. pembagian")
    print("5. keluar")

    # Meminta user memasukkan pilihan
    pilihan = input("Masukkan pilihan 1/2/3/4/5: ")
    
    # Jika user memilih 5, keluar dari program
    if pilihan == '5':
        print("Terima kasih telah menggunakan kalkulator sederhana!")
        break  # Menghentikan loop while
    
    # Meminta user memasukkan angka pertama dan kedua
    # float() mengkonversi input string menjadi angka desimal
    angka1 = float(input("Masukkan angka pertama: "))
    angka2 = float(input("Masukkan angka kedua: "))

    # Mengecek pilihan user dan menjalankan operasi yang sesuai
    if pilihan == '1':  # Jika pilih 1, lakukan penjumlahan
        hasil = penjumlahan(angka1, angka2)  # Panggil fungsi penjumlahan
        print("Hasil penjumlahan =", hasil)  # Tampilkan hasil
    elif pilihan == '2':  # Jika pilih 2, lakukan pengurangan
        hasil = pengurangan(angka1, angka2)  # Panggil fungsi pengurangan
        print("Hasil pengurangan =", hasil)  # Tampilkan hasil
    elif pilihan == '3':  # Jika pilih 3, lakukan perkalian
        hasil = perkalian(angka1, angka2)  # Panggil fungsi perkalian
        print("Hasil perkalian =", hasil)  # Tampilkan hasil
    elif pilihan == '4':  # Jika pilih 4, lakukan pembagian
        hasil = pembagian(angka1, angka2)  # Panggil fungsi pembagian
        print("Hasil pembagian =", hasil)  # Tampilkan hasil
    else:  # Jika pilihan bukan 1-5
        print("Pilihan tidak valid, silakan coba lagi.")  # Tampilkan pesan error