# Pola segitiga kiri 
baris = 5  # jumlah baris segitiga
print("Segitiga Kiri")
for i in range(1, baris + 1):          # loop luar untuk baris
    for j in range(1, i + 1):          # loop dalam untuk kolom
        print("*", end="")             # cetak bintang tanpa pindah baris
    print()                            # pindah ke baris berikutnya
