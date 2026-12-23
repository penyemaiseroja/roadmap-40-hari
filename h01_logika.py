#soal 4
n = int(input("masukkan angka: "))
if bool(n % 2):
    print("ganjil")
else:
    print("genap")

#soal 5
nilai = int(input("masukkan nilai: "))
if nilai >= 80:
    print("A (lulus mantap)")
elif nilai >= 65:
    print("B (lulus)")
elif nilai >= 50:
    print("C (lulus tipis)")
else:
    print("remedial")

#soal 6
s = int(input("total belanja: "))
if s >= 100000:
    print(s - s/10)
elif s >= 50000:
    print(s - s/20)
else:
    print(s)

#soal 7
t = int(input("masukkan tahun: "))
if t % 4 == 0 and t % 100 != 0 or t % 400 == 0:
    print(t, "adalah tahun kabisat")
else:
    print(t, "bukan tahun kabisat")

#soal 8
username_benar = "penyemai"
password_benar = "huruf"
masuk_user = input("masukkan username: ")
masuk_pass = input("masukkan password: ")
if masuk_user == username_benar and masuk_pass == password_benar:
    print("login berhasil")
else:
    print("username atau password salah")

#soal 9
n1 = float(input())
op = input()
n2 = float(input())
if op == "+":
    print(n1 + n2)
elif op == "-":
    print(n1 - n2) 
elif op == "*":
    print(n1 * n2)
elif op == "/":
    if n2 == 0:
        print("error: tidak bisa dibagi nol")
    else:
        print(n1 / n2)
else:
    print("error: tanda operasional tidak terdaftar")
#soal 10
m1 = int(input("masukkan angka ke-1: "))    
m2 = int(input("masukkan angka ke-2: "))
m3 = int(input("masukkan angka ke-3: "))
if m1 > m2 and m1 > m3:
    print(m1)
elif m2 > m1 and m2 > m3:
    print(m2)
else:
    print(m3)