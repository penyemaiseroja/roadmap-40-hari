daftar = [
    {"nama_barang": "air mineral 1,5 liter", "harga": 6000, "jumlah": 4},
    {"nama_barang": "sabun cair", "harga": 4000, "jumlah": 4},
    {"nama_barang": "shampo sachet", "harga": 2000, "jumlah": 5},
    {"nama_barang": "1 kg beras", "harga": 16000, "jumlah": 2},
    {"nama_barang": "1 kg telur", "harga": 22000, "jumlah": 1},
]
while True:
    nama_barang = input("masukkan nama_barang: ")
    if not nama_barang:
        break
    harga = int(input("masukkan harga: "))
    jumlah = int(input("masukkan jumlah: "))
    data_baru = {"nama_barang": nama_barang, "harga": harga, "jumlah": jumlah}
    daftar.append(data_baru)
total = 0
frek = 0
barang_termahal = daftar[0]
nama_unik = set()
for belanja in daftar:
    print(f"nama: {belanja['nama_barang']}, harga: {belanja['harga']}, jumlah: {belanja['jumlah']}" )
    total += belanja['harga'] * belanja['jumlah']
    frek += belanja['jumlah']
    nama_unik.add(belanja['nama_barang'])
    if belanja['harga'] > barang_termahal['harga']:
        barang_termahal = belanja
print(f"total harga {total}")
print(f"rata rata {total / frek}")
#barang_termahal = max(daftar, key=lambda item: item['harga'])
print(f"barang termahal: {barang_termahal['nama_barang']} (Rp{barang_termahal['harga']})")
print(f"daftar nama unik: {nama_unik}")