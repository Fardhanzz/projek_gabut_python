nama = input('Silahkan masukkan nama Anda disini: ')

if len(nama) <= 3:
    print("nama harus setidaknya 3 karakter!")
elif len(nama) >= 50:
    print("nama maksimal 50 karakter!")
else:
    print("nama yang bagus! :)")
