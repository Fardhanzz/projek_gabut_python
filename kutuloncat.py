import random

start = input('Registrasi Nama Anda (Pastikan dengan nama panggilan): ')
next_step = input(f'Halo {start.upper()}! Mari kita pecahkan teka teki! Masukkan kata sandi untuk memulai: ')
kata_sandi = 'kutuloncat'
if next_step == kata_sandi:
    print('Selamat datang di Game KUTU LONCAT!')
    pilihan_user = input('''[___] [___] [___] [___] [___]
disini terdapat 5 lubang, manakah yang menurutmu ada anomalinya? (pilih angka 1-5): ''')
    anomali = str(random.randint(1, 5))
    if anomali == pilihan_user:
        print("Selamat, jawaban Anda benar!")
    else:
        print('Sayang sekali, pilihan Anda SALAH!')
    print(f'Anomali ada di lubang ke {anomali}, sedangkan pilihan Anda ada di {pilihan_user}')
else:
    print('Maaf, kata sandi Anda salah! Silahkan coba lagi')