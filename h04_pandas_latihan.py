import pandas as pd
df = pd.read_csv("titanic.csv")

#jumlah baris dan kolom
print("ukuran tabel:", df.shape)

#nama kolom dan tipe data
print("\n---info tabel---")
df.info()

#jumlah data kosong pada kolom
print("\n---data kosong---")
print(df.isna().sum())

# n baris teratas dan terbawah
print("\n---5 baris teratas---")
print(df.head(5))
print("\n---5 baris terbawah---")
print(df.tail(5))

print("\n===ringkasan age===")
print("rata rata :", df["Age"].mean())
print("terbesar :", df["Age"].max())
print("terkecil :", df["Age"].min())

#selamat
selamat = df[df["Survived"] == 1]
print("\n---jumlah penumpang selamat---")
print(selamat.shape[0], "orang")
print(selamat[["Name", "Sex", "Age", "Pclass"]].head(5))

#dua syarat
cewe_vip = df[(df["Pclass"] == 1) & (df["Sex"] == "female") & (df["Survived"] == 0)]
print("\n---cewe vip tidak selamat---")
print(cewe_vip[["Name", "Survived"]].head(5))
print(len(cewe_vip), "orang")
print(cewe_vip.shape[0], "orang")

#sorting fare mahal ke murah
urut_tiket = df.sort_values("Fare", ascending=False)
print("\n--- 5 tiket termahal---")
print(urut_tiket[["Name", "Pclass", "Fare", "Survived"]].head(5))

#mean harga tiket per kelas
mean = df.groupby("Pclass")["Fare"].mean()
print("\n---rata rata harga tiket per kelas---")
print(mean)

#persentase selamat berdasarkan gender
gender_survive = df.groupby("Sex")["Survived"].mean()
print(gender_survive)

#merge tabel?
tabel_pelabuhan = pd.DataFrame({
    "Embarked": ["S", "C", "Q"],
    "nama_pelabuhan": ["Southampton", "Cherbourg", "Queenstown"]
})

df_gabungan = pd.merge(df, tabel_pelabuhan, on="Embarked", how="left")
print("\n---hasil merge---")
print(df_gabungan[["Name", "Embarked", "nama_pelabuhan"]].head(5))