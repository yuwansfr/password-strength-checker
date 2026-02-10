passw = input('masukkan password : ')
ada_angka = False
ada_simbol = False
huruf_besar = False
huruf_kecil = False

for huruf in passw: # disini kita cek satu persatu
    if huruf.isdigit():
        ada_angka = True
    if huruf.isupper():
        huruf_besar = True
    if huruf.islower():
        huruf_kecil = True
    if not huruf.isalpha() and not huruf.isdigit():
        ada_simbol = True

# validasi cek panjang password dulu
if len(passw) < 8:
    print('password lemah')

# validasi kelengkapan
elif not huruf_besar or not huruf_kecil or not ada_angka or not ada_simbol:
    print('password lemah')

# ===== bagian ini hanya jalan kalau password valid =====
else:
    skor = 0
    if huruf_besar:
        skor = skor + 1
    if ada_angka:
        skor = skor + 1
    if ada_simbol:
        skor = skor + 1
    if huruf_kecil:
        skor = skor + 1

    print('skor = ' , skor)

    # nilai kekuatan
    if skor <= 2:
        print('password lemah')
    elif skor == 3:
        print('password sedang')
    else:
        print('password kuat')
