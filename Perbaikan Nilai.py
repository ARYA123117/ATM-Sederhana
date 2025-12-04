print("Selamat datang di ATM ")
saldo = 1000000
pin = 1234
riwayat_transaksi = []
for kesempatan in range(3, 0, -1):
    print ("PIN Harus 4 digit")
    pin1 = int(input("Masukkan PIN: "))
    if pin1 != pin:
        print(f"PIN salah. Anda memiliki {kesempatan-1} kesempatan lagi.")
    if pin1 == pin:
        print("Selamat datang di ATM")
        while True:
            print("Menu:")
            print("1. Cek saldo")
            print("2. Tarik tunai")
            print("3. Setor tunai")
            print("4. Transfer")
            print("5. lihat Riwayat transaksi")
            print("6. Ubah PIN")
            print("7. Keluar")
            pilihan = input("Pilih menu (1/2/3/4/5/6/7): ")
            if pilihan == '1':
                print(f"Saldo Anda: Rp {saldo}")
            elif pilihan == '2':
                jumlah_tarik = int(input("Masukkan jumlah yang ingin ditarik: Rp "))
                if jumlah_tarik > saldo:
                    print("Saldo tidak mencukupi.")
                else:
                    saldo -= jumlah_tarik
                    print(f"Penarikan berhasil. Saldo Anda sekarang: Rp {saldo}")
                    riwayat_transaksi.append(f"Penarikan: Rp {jumlah_tarik}")
            elif pilihan == '3':
                jumlah_setor = int(input("Masukkan jumlah yang ingin disetor: Rp "))
                saldo += jumlah_setor
                print(f"Setoran berhasil. Saldo Anda sekarang: Rp {saldo}")
                riwayat_transaksi.append(f"Setoran: Rp {jumlah_setor}")
            elif pilihan == '4':
                rekening_tujuan = input("Masukkan nomor rekening tujuan: ")
                jumlah_transfer = int(input("Masukkan jumlah yang ingin ditransfer: Rp "))
                if jumlah_transfer > saldo:
                    print("Saldo tidak mencukupi.")
                else:
                    saldo -= jumlah_transfer
                    print(f"Transfer sebesar Rp {jumlah_transfer} ke rekening {rekening_tujuan} berhasil. Saldo Anda sekarang: Rp {saldo}")
                    riwayat_transaksi.append(f"Transfer: Rp {jumlah_transfer} ke rekening {rekening_tujuan}")
            elif pilihan == '5':
                if not riwayat_transaksi:
                    print("Belum ada riwayat transaksi.")
                else:
                    print("Riwayat transaksi:")
                    for transaksi in riwayat_transaksi:
                        print(transaksi)
            elif pilihan == '6':
                print("Apakah anda ingin mengganti PIN anda")
                ganti_pin = input("Masukkan iya jika ingin untuk mengganti PIN atau tidak untuk keluar: ")
                if ganti_pin == "iya":
                    pin_baru = int(input("Masukkan PIN baru Anda: "))
                    pin = pin_baru
                    print("PIN berhasil diubah.")
                    print("PIN baru Anda adalah:", pin)
            elif pilihan == '7':
                print("Terima kasih telah menggunakan ATM. Sampai jumpa")
                break
            else:
                print("Pilihan tidak valid Silakan coba lagi")
        break
    if kesempatan-1 == 0:
        print("Akun Anda diblokir Silakan hubungi Bank untuk informasi lebih lanjut")
        break