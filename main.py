usernameBenar = 'admin'
passwBenar = 'admin'
percobaan = 3

while True > 0:
    username = input('masukkan username : ')
    passw = input('masukkan password : ')

    if username == usernameBenar and passw == passwBenar:
        print('login berhasil')
        break
    else:
        percobaan -= 1
        print('username atau password salah! sialahkan masukkan kembali')
        print('sisa percobaan', percobaan)

        if percobaan == 0:
            print('akun ada terkunci, percobaan login terlalu banyak')
            break