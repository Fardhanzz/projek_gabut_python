import random

print('''Haloo!! Selamat datang di Game Tebak Angka Gue!
Silahkan tebak angka dibawah ini dengan benar!''')
hasil_tebakan = random.randint(1, 3)
jumlah_tebakan = 0
batas_tebakan = 3
while jumlah_tebakan < batas_tebakan:
    tebak = int(input("tebak: "))
    jumlah_tebakan += 1
    nyawa = batas_tebakan - jumlah_tebakan
    if tebak == hasil_tebakan:
        print("Selamat Kamu Menang!")
        break
    else:
        if nyawa > 0:
            print(f'Salah, nyawa Anda tersisa {nyawa}, silahkan coba lagi!')
else:
    print("Anda Kalah")