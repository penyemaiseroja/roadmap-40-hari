daftar = [
    {"nama_barang": "air mineral 1,5 liter", "harga": 6000, "jumlah": 4},
    {"nama_barang": "sabun cair", "harga": 4000, "jumlah": 4},
    {"nama_barang": "shampo sachet", "harga": 2000, "jumlah": 5},
    {"nama_barang": "1 kg beras", "harga": 16000, "jumlah": 2},
    {"nama_barang": "1 kg telur", "harga": 22000, "jumlah": 1},
]
def tampilkan_daftar(data):
    if not data:
        print("Daftar belanja masih kosong.")
        return
    for item in data:
        print(f"nama barang: {item["nama_barang"]}, harga: {item["harga"]}, jumlah: {item["jumlah"]}")
def hitung_total(data):
    if not data:
        print("Daftar belanja masih kosong.")
        return
    total = 0
    frek = 0
    for i in data:
        total += i["harga"] * i["jumlah"]
        frek += i['jumlah']
    hasil = {
        "total" : total,
        "frek" : frek
    }
    return hasil
def ratarata_dan_termahal(data):
    if not data:
        print("Daftar belanja masih kosong.")
        return
    hasil = hitung_total(data)
    total = hasil['total']
    frek = hasil['frek']
    if frek == 0:
        print("jumlah barang 0, tidak bisa menghitung rata rata")
    else:
        rata_rata = total / frek
        print(f"rata rata harga per barang: Rp{rata_rata:.2f}")
    termahal = max(data, key=lambda item: item['harga'])
    print(f"barang termahal: {termahal['nama_barang']} (Rp{termahal['harga']})")
def tampilkan_nama_unik(data):
    if not data:
        print("Daftar belanja masih kosong.")
        return
    nama_unik = {i['nama_barang'] for i in data}
    for i in nama_unik:
        print(f"- {i}")

#menu
print("Pilihan '1' (Tambah data)\n" \
      "Pilihan '2' (Tampilkan semua + total)\n" \
      "Pilihan '3' (Rata-rata / termahal)\n" \
      "Pilihan '4' (Nama unik)\n" \
      "Pilihan '5' (Keluar)")
while True:
    pilihan = input("masukkan pilihan: ")
    if pilihan == "1":
        while True:
            nama_barang = input("masukkan nama_barang: ")
            if not nama_barang:
                print("penambahan data selesai")
                break
            harga = int(input("masukkan harga: "))
            jumlah = int(input("masukkan jumlah: "))
            data_baru = {"nama_barang": nama_barang, "harga": harga, "jumlah": jumlah}
            daftar.append(data_baru)
    elif pilihan == "2":
        tampilkan_daftar(daftar)
        hasil = hitung_total(daftar)
        print(f"total harga: {hasil['total']}, jumlah barang: {hasil['frek']}")
    elif pilihan == "3":
        ratarata_dan_termahal(daftar)
    elif pilihan == "4":
        tampilkan_nama_unik(daftar)
    elif pilihan == "5":
        print("keluar dari program, sampai jumpa!")
        break
    else:
        print("pilihan tidak terdaftar, pilih 1 - 5")