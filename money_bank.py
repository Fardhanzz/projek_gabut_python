#PROYEK "Digital Bank & Transaction Ledger"
bank_customer = {
    "T001": {
        "nama": "Agus",
        "password": "223",
        "balance": 1000,
        "history": []
    },
    "T002": {
        "nama": "Yono",
        "password": "778",
        "balance": 700,
        "history": []
    },
    "T003": {
        "nama": "Santo",
        "password": "881",
        "balance": 500,
        "history": []
    }
}
percobaan_id = 0
limit_id = 3
while percobaan_id < limit_id:
    print("FRDHN PRIVATE LEDGER SYSTEM")
    id_pengirim = input("Masukkan ID Pengguna: ")
    if id_pengirim in bank_customer:
        print("ID Ditemukan")
        percobaan_pw = 0
        limit_pw = 3
        while percobaan_pw < limit_pw:
            masuk_pw = (input("Masukkan Password ID: "))
            if masuk_pw == bank_customer[id_pengirim]["password"]:
                while True:
                    print('''
***->WELCOME TO "FRDHN PRIVATE LEDGER TRANSACTION"<-***
Transfer Money (1)
Account Check (2)
History Tracking (3)
Statistics (4)
QUIT (0)
                ''')
                    input_user = input("> ")
                    if input_user == "0":
                        break
                    elif input_user == "1":
                        id_penerima = input("Masukkan ID Penerima: ")
                        if id_penerima in bank_customer:
                            print(f'''ID Ditemukan! Berikut Rinciannya!
nama: {bank_customer[id_penerima]["nama"]}
balance : ${bank_customer[id_penerima]["balance"]}
                            ''')
                            konfirmasi = input("Apakah Benar? Y/N: ").upper()
                            if konfirmasi == "Y":
                                nominal_tf = int(input("Sebutkan Nominal Transfer: "))
                                if bank_customer[id_pengirim]["balance"] < nominal_tf:
                                    print("MAAF SALDO ANDA TIDAK MENCUKUPI")
                                elif bank_customer[id_pengirim]["balance"] >= nominal_tf:
                                    #Status Pengirim
                                    bank_customer[id_pengirim]["balance"] -= nominal_tf
                                    log_pengirim = f'->Telah Mentransfer Uang Ke: {id_penerima}, nominal: ${nominal_tf}'
                                    bank_customer[id_pengirim]["history"].append(log_pengirim)
                                    #Status Penerima
                                    bank_customer[id_penerima]["balance"] += nominal_tf
                                    log_penerima = f'->Terima Transfer Dari: {id_pengirim}, nominal: ${nominal_tf}'
                                    bank_customer[id_penerima]["history"].append(log_penerima)
                                    print("TRANSAKSI ANDA BERHASIL!")
                            elif konfirmasi == "N":
                                continue
                            else:
                                print("PERINTAH TIDAK DIMENGERTI")
                        else:
                            print("ID TIDAK DITEMUKAN")
                    elif input_user == "2":
                        print(f'''~***PROFIL AKUN ANDA***~
nama: {bank_customer[id_pengirim]["nama"]}
balance: ${bank_customer[id_pengirim]["balance"]}
riwayat transaksi: {bank_customer[id_pengirim]["history"]}
''')
                    elif input_user == "3":
                        id_user = input("Masukan ID User: ")
                        if id_user in bank_customer:
                            print(f'''~RIWAYAT TRANSAKSI PENGGUNA~
nama: {bank_customer[id_user]["nama"]}
riwayat transaksi: {bank_customer[id_user]["history"]}
                                  ''')
                        else:
                            print("ID TIDAK DITEMUKAN")
                    elif input_user == "4":
                        print('''~STATISTIC USER ON FRDHN PRIVATE LEDGER''')
                        uang_beredar = 0
                        total_user = len(bank_customer)
                        for id_nasabah in bank_customer:
                            saldo_user = bank_customer[id_nasabah]["balance"]
                            uang_beredar += saldo_user
                        print(f'''
TOTAL PENGGUNA : {total_user}
UANG BEREDAR : ${uang_beredar}
''')
                    else:
                        print("FORMAT TIDAK DIMENGERTI")
            else:
                percobaan_pw += 1
                print("Password Salah!")
        else:
            print("AKSES ANDA DIBLOKIR!")
            break
    else: percobaan_id += 1
    print("ID TIDAK DITEMUKAN!")
else:
    print("AKSES ANDA DIBLOKIR!")