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

if len(passw) < 8:
    print('password terlalu lemah')
elif not huruf_besar:
    print('password harus mengandung huruf besar')
elif not huruf_kecil:
    print('password harus mengandung huruf kecil')
elif not ada_angka:
    print('password harus mengandung angka')
elif not ada_simbol:
    print('password harus mengandung simbol')
else:
    print('password cukup kuat')