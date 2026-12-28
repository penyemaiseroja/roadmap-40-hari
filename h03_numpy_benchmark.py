import csv
import time
import numpy as np

print("---baca csv---")
try:
    with open("tes.csv", mode="r", encoding="utf=8") as file:
        pembaca = csv.DictReader(file)
        for baris in pembaca:
            print(f"{baris['nama']} dapat nilai {baris['nilai']} dari {baris['kota']}")
except FileNotFoundError:
    print("error woi! filenya nggak ketemu, cek nama atau lokasi coba")
print("\n---adu cepet---")
data_list = list(range(1_000_000))
data_numpy = np.arange(1_000_000)

#--- cara py biasa
mulai_list = time.perf_counter()

hasil_list = []
for angka in data_list:
    hasil_list.append(angka * 2)

selesai_list = time.perf_counter()
durasi_list = selesai_list - mulai_list
print(f"waktu list biasa: {durasi_list:.5f} detik")

#---cara numpy
mulai_np = time.perf_counter()
hasil_np = data_numpy * 2
selesai_np = time.perf_counter()
durasi_np = selesai_np - mulai_np
print(f"waktu numpy: {durasi_np:.5f} detik")

#--- perbandingan
if durasi_np > 0:
    perbandingan = durasi_list / durasi_np
    print(f"NumPy lebih cepat sekitar {perbandingan:.1f}x lipat!")