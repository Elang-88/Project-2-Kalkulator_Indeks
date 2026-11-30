# Program KalkulatorNilaiAkhir
# Program ini digunakan untuk menghitung nilai yang dibutuhkan untuk mendapat indeks nilai yang diinginkan

# Kamus
# berjalan : Boolean
# daftar_indeks : array of String
# batas_jenis1, batas_jenis2 : array of int
# riwayat : array of String

# Array daftar indeks dan batas nilai minimalnya
# batas_jenis1 dipakai Matematika, Kimia, Berpikir Komputasional, dan Prinsip Berkelanjutan
# batas_jenis2 dipakai Fisika
daftar_indeks = ['A', 'AB', 'B', 'BC', 'C', 'D', 'E']
batas_jenis1 = [80, 73, 65, 57, 50, 35, 0]
batas_jenis2 = [75, 68, 60, 55, 50, 45, 0]

# Array untuk menyimpan riwayat perhitungan
riwayat = []

# Fungsi menampilkan menu
def menu_utama():
    # Algoritma
    print()
    print("======== Menu Utama ========")
    print("Pilihan Mode yang Tersedia:")
    print("1. Kalkulator Indeks Mata Kuliah")
    print("2. Kalkulator Target Nilai")
    print("3. Riwayat Perhitungan")
    print("4. Keluar")
    return
# Fungsi menampilkan riwayat perhitungan
def lihat_riwayat():
    # Kamus
    # i : int

    # Algoritma
    print()
    print("======== Riwayat Perhitungan ========")
    if len(riwayat) == 0:
        print("Belum ada perhitungan")
    else:
        for i in range(len(riwayat)):
            print(str(i + 1) + ". " + riwayat[i])
    return
# Fungsi mata kuliah Matematika Dasar I
def matematika():
    # Kamus
    # indeks : String
    # PKH, KBF1, KBF2, proyek_mini, UTS, UAS : int
    # nilai : float

    # Algoritma
    print("======== Matematika Dasar I ========")
    PKH = int(input("Masukkan nilai tugas = "))
    KBF1 = int(input("Masukkan nilai KBF ke-1 = "))
    KBF2 = int(input("Masukkan nilai KBF ke-2 = "))
    proyek_mini = int(input("Masukkan nilai proyek mini = "))
    UTS = int(input("Masukkan nilai UTS = "))
    UAS = int(input("Masukkan nilai UAS = "))
    nilai = float(PKH * 0.1) + float(KBF1 * 0.05) + float(KBF2 * 0.05) + float(proyek_mini * 0.1) + float(UTS * 0.35) + float(UAS * 0.35)

    if nilai >= 80:
        indeks = 'A'
    elif nilai >= 73 and nilai < 80:
        indeks = 'AB'
    elif nilai >= 65 and nilai < 73:
        indeks = 'B'
    elif nilai >= 57 and nilai < 65:
        indeks = 'BC'
    elif nilai >= 50 and nilai < 57:
        indeks = 'C'
    elif nilai >= 35 and nilai < 50:
        indeks = 'D'
    elif nilai < 35:
        indeks = 'E'

    print("Indeks nilai Mata Kuliah Matematika I =", indeks)
    riwayat.append("Indeks Matematika Dasar I = " + indeks)
    return
# Fungsi mata kuliah Fisika Dasar I
def fisika():
    # Kamus
    # indeks : String
    # AU1, AU2, AT, AK, LCE : int
    # nilai : float

    # Algoritma
    print("======== Fisika Dasar I ========")
    AU1 = int(input("Masukkan nilai Ujian I (AU1) = "))
    AU2 = int(input("Masukkan nilai Ujian II (AU2) = "))
    AT = int(input("Masukkan nilai tugas (AT) = "))
    AK = int(input("Masukkan nilai kuis (AK) = "))
    LCE = int(input("Masukkan nilai tugas besar (LCE) = "))
    nilai = float(AU1 * 0.3) + float(AU2 * 0.3) + float(AT * 0.15) + float(AK * 0.15) + float(LCE * 0.1)

    if nilai >= 75:
        indeks = 'A'
    elif nilai >= 68 and nilai < 75:
        indeks = 'AB'
    elif nilai >= 60 and nilai < 68:
        indeks = 'B'
    elif nilai >= 55 and nilai < 60:
        indeks = 'BC'
    elif nilai >= 50 and nilai < 55:
        indeks = 'C'
    elif nilai >= 45 and nilai < 50:
        indeks = 'D'
    elif nilai < 45:
        indeks = 'E'

    print("Indeks nilai Mata Kuliah Fisika Dasar I =", indeks)
    riwayat.append("Indeks Fisika Dasar I = " + indeks)
    return
# Fungsi mata kuliah Kimia Dasar I
def kimia():
    # Kamus
    # indeks : String
    # tugas, kuis1, kuis2, UTS, UAS : int
    # kuis, nilai : float

    # Algoritma
    print("======== Kimia Dasar I ========")
    tugas = int(input("Masukkan nilai tugas = "))
    kuis1 = int(input("Masukkan nilai kuis ke-1 = "))
    kuis2 = int(input("Masukkan nilai kuis ke-2 = "))
    UTS = int(input("Masukkan nilai UTS = "))
    UAS = int(input("Masukkan nilai UAS = "))
    kuis = float(kuis1 + kuis2) / 2
    nilai = float(tugas * 0.05) + float(kuis * 0.25) + float(UTS * 0.35) + float(UAS * 0.35)

    if nilai >= 80:
        indeks = 'A'
    elif nilai >= 73 and nilai < 80:
        indeks = 'AB'
    elif nilai >= 65 and nilai < 73:
        indeks = 'B'
    elif nilai >= 57 and nilai < 65:
        indeks = 'BC'
    elif nilai >= 50 and nilai < 57:
        indeks = 'C'
    elif nilai >= 35 and nilai < 50:
        indeks = 'D'
    elif nilai < 35:
        indeks = 'E'

    print("Indeks nilai Mata Kuliah Kimia Dasar I =", indeks)
    riwayat.append("Indeks Kimia Dasar I = " + indeks)
    return
# Fungsi mata kuliah Berpikir Komputasional
def berpikir_komputasional():
    # Kamus
    # indeks : String
    # UTS, projek1, projek2, kuis, praktikum, tugas_kelas : int
    # nilai : float

    # Algoritma
    print("======== Berpikir Komputasional ========")
    UTS = int(input("Masukkan nilai UTS = "))
    projek1 = int(input("Masukkan nilai Projek I = "))
    projek2 = int(input("Masukkan nilai Projek II = "))
    kuis = int(input("Masukkan nilai kuis = "))
    praktikum = int(input("Masukkan nilai praktikum = "))
    tugas_kelas = int(input("Masukkan nilai tugas kelas = "))
    nilai = float(UTS * 0.35) + float(projek1 * 0.25) + float(projek2 * 0.25) + float(kuis * 0.05) + float(praktikum * 0.1) + float(tugas_kelas * 0.025)

    if nilai >= 80:
        indeks = 'A'
    elif nilai >= 73 and nilai < 80:
        indeks = 'AB'
    elif nilai >= 65 and nilai < 73:
        indeks = 'B'
    elif nilai >= 57 and nilai < 65:
        indeks = 'BC'
    elif nilai >= 50 and nilai < 57:
        indeks = 'C'
    elif nilai >= 35 and nilai < 50:
        indeks = 'D'
    elif nilai < 35:
        indeks = 'E'

    print("Indeks nilai Mata Kuliah Berpikir Komputasional =", indeks)
    riwayat.append("Indeks Berpikir Komputasional = " + indeks)
    return
# Fungsi mata kuliah Pengantar Prinsip Berkelanjutan
def berkelanjutan():
    # Kamus
    # indeks : String
    # kuis, tugas_kelompok, UTS, laporan, media : int
    # nilai : float

    # Algoritma
    print("======== Pengantar Prinsip Berkelanjutan ========")
    kuis = int(input("Masukkan nilai kuis online = "))
    tugas_kelompok = int(input("Masukkan nilai tugas kelas berkelompok = "))
    UTS = int(input("Masukkan nilai UTS = "))
    laporan = int(input("Masukkan nilai activity reports = "))
    media = int(input("Masukkan nilai popular media = "))
    nilai = float(kuis * 0.1) + float(tugas_kelompok * 0.1) + float(UTS * 0.3) + float(laporan * 0.35) + float(media * 0.15)

    if nilai >= 80:
        indeks = 'A'
    elif nilai >= 73 and nilai < 80:
        indeks = 'AB'
    elif nilai >= 65 and nilai < 73:
        indeks = 'B'
    elif nilai >= 57 and nilai < 65:
        indeks = 'BC'
    elif nilai >= 50 and nilai < 57:
        indeks = 'C'
    elif nilai >= 35 and nilai < 50:
        indeks = 'D'
    elif nilai < 35:
        indeks = 'E'

    print("Indeks nilai Mata Kuliah Pengantar Prinsip Berkelanjutan =", indeks)
    riwayat.append("Indeks Pengantar Prinsip Berkelanjutan = " + indeks)
    return
# Fungsi target nilai Matematika Dasar I
def target_matematika():
    # Kamus
    # target, nama_kosong : String
    # PKH, KBF1, KBF2, proyek_mini, UTS, UAS : String
    # kosong, hasil, i : int
    # batas, total, bobot, butuh : float

    # Algoritma
    print("======== Matematika Dasar I (Target Nilai) ========")
    target = input("Indeks yang dituju (A/AB/B/BC/C/D/E): ").upper()
    batas = -1
    for i in range(len(daftar_indeks)):
        if target == daftar_indeks[i]:
            batas = batas_jenis1[i]
    if batas == -1:
        print("Indeks yang dipilih tidak valid")
        return

    print("Kosongkan (tekan Enter) untuk SATU nilai yang dicari")
    PKH = input("Masukkan nilai tugas = ")
    KBF1 = input("Masukkan nilai KBF ke-1 = ")
    KBF2 = input("Masukkan nilai KBF ke-2 = ")
    proyek_mini = input("Masukkan nilai proyek mini = ")
    UTS = input("Masukkan nilai UTS = ")
    UAS = input("Masukkan nilai UAS = ")

    kosong = 0
    total = 0
    bobot = 0
    nama_kosong = ""
    if PKH == "":
        kosong += 1
        bobot = 0.1
        nama_kosong = "tugas"
    else:
        total += float(PKH) * 0.1
    if KBF1 == "":
        kosong += 1
        bobot = 0.05
        nama_kosong = "KBF ke-1"
    else:
        total += float(KBF1) * 0.05
    if KBF2 == "":
        kosong += 1
        bobot = 0.05
        nama_kosong = "KBF ke-2"
    else:
        total += float(KBF2) * 0.05
    if proyek_mini == "":
        kosong += 1
        bobot = 0.1
        nama_kosong = "proyek mini"
    else:
        total += float(proyek_mini) * 0.1
    if UTS == "":
        kosong += 1
        bobot = 0.35
        nama_kosong = "UTS"
    else:
        total += float(UTS) * 0.35
    if UAS == "":
        kosong += 1
        bobot = 0.35
        nama_kosong = "UAS"
    else:
        total += float(UAS) * 0.35

    if kosong != 1:
        print("Kosongkan tepat satu nilai saja, silahkan ulangi")
    else:
        butuh = (batas - total) / bobot
        if butuh <= 0:
            print("Indeks", target, "sudah pasti tercapai")
            riwayat.append("Target " + target + " Matematika Dasar I : sudah pasti tercapai")
        elif butuh <= 100:
            hasil = int(butuh)
            if hasil < butuh - 0.000001:
                hasil += 1
            print("Untuk mendapat indeks", target, "nilai", nama_kosong, "anda harus minimal", hasil)
            riwayat.append("Target " + target + " Matematika Dasar I : nilai " + nama_kosong + " minimal " + str(hasil))
        else:
            print("Nilai anda tidak mencukupi untuk indeks", target)
            riwayat.append("Target " + target + " Matematika Dasar I : tidak dapat dicapai")
    return
# Fungsi target nilai Fisika Dasar I
def target_fisika():
    # Kamus
    # target, nama_kosong : String
    # AU1, AU2, AT, AK, LCE : String
    # kosong, hasil, i : int
    # batas, total, bobot, butuh : float

    # Algoritma
    print("======== Fisika Dasar I (Target Nilai) ========")
    target = input("Indeks yang dituju (A/AB/B/BC/C/D/E): ").upper()
    batas = -1
    for i in range(len(daftar_indeks)):
        if target == daftar_indeks[i]:
            batas = batas_jenis2[i]
    if batas == -1:
        print("Indeks yang dipilih tidak valid")
        return

    print("Kosongkan (tekan Enter) untuk SATU nilai yang dicari")
    AU1 = input("Masukkan nilai Ujian I (AU1) = ")
    AU2 = input("Masukkan nilai Ujian II (AU2) = ")
    AT = input("Masukkan nilai tugas (AT) = ")
    AK = input("Masukkan nilai kuis (AK) = ")
    LCE = input("Masukkan nilai tugas besar (LCE) = ")

    kosong = 0
    total = 0
    bobot = 0
    nama_kosong = ""
    if AU1 == "":
        kosong += 1
        bobot = 0.3
        nama_kosong = "Ujian I (AU1)"
    else:
        total += float(AU1) * 0.3
    if AU2 == "":
        kosong += 1
        bobot = 0.3
        nama_kosong = "Ujian II (AU2)"
    else:
        total += float(AU2) * 0.3
    if AT == "":
        kosong += 1
        bobot = 0.15
        nama_kosong = "tugas (AT)"
    else:
        total += float(AT) * 0.15
    if AK == "":
        kosong += 1
        bobot = 0.15
        nama_kosong = "kuis (AK)"
    else:
        total += float(AK) * 0.15
    if LCE == "":
        kosong += 1
        bobot = 0.1
        nama_kosong = "tugas besar (LCE)"
    else:
        total += float(LCE) * 0.1

    if kosong != 1:
        print("Kosongkan tepat satu nilai saja, silahkan ulangi")
    else:
        butuh = (batas - total) / bobot
        if butuh <= 0:
            print("Indeks", target, "sudah pasti tercapai")
            riwayat.append("Target " + target + " Fisika Dasar I : sudah pasti tercapai")
        elif butuh <= 100:
            hasil = int(butuh)
            if hasil < butuh - 0.000001:
                hasil += 1
            print("Untuk mendapat indeks", target, "nilai", nama_kosong, "anda harus minimal", hasil)
            riwayat.append("Target " + target + " Fisika Dasar I : nilai " + nama_kosong + " minimal " + str(hasil))
        else:
            print("Nilai anda tidak mencukupi untuk indeks", target)
            riwayat.append("Target " + target + " Fisika Dasar I : tidak dapat dicapai")
    return
# Fungsi target nilai Kimia Dasar I
def target_kimia():
    # Kamus
    # target, nama_kosong : String
    # tugas, kuis1, kuis2, UTS, UAS : String
    # kosong, hasil, i : int
    # batas, total, bobot, butuh : float

    # Algoritma
    print("======== Kimia Dasar I (Target Nilai) ========")
    target = input("Indeks yang dituju (A/AB/B/BC/C/D/E): ").upper()
    batas = -1
    for i in range(len(daftar_indeks)):
        if target == daftar_indeks[i]:
            batas = batas_jenis1[i]
    if batas == -1:
        print("Indeks yang dipilih tidak valid")
        return

    print("Kosongkan (tekan Enter) untuk SATU nilai yang dicari")
    tugas = input("Masukkan nilai tugas = ")
    kuis1 = input("Masukkan nilai kuis ke-1 = ")
    kuis2 = input("Masukkan nilai kuis ke-2 = ")
    UTS = input("Masukkan nilai UTS = ")
    UAS = input("Masukkan nilai UAS = ")

    kosong = 0
    total = 0
    bobot = 0
    nama_kosong = ""
    if tugas == "":
        kosong += 1
        bobot = 0.05
        nama_kosong = "tugas"
    else:
        total += float(tugas) * 0.05
    if kuis1 == "":
        kosong += 1
        bobot = 0.125
        nama_kosong = "kuis ke-1"
    else:
        total += float(kuis1) * 0.125
    if kuis2 == "":
        kosong += 1
        bobot = 0.125
        nama_kosong = "kuis ke-2"
    else:
        total += float(kuis2) * 0.125
    if UTS == "":
        kosong += 1
        bobot = 0.35
        nama_kosong = "UTS"
    else:
        total += float(UTS) * 0.35
    if UAS == "":
        kosong += 1
        bobot = 0.35
        nama_kosong = "UAS"
    else:
        total += float(UAS) * 0.35

    if kosong != 1:
        print("Kosongkan tepat satu nilai saja, silahkan ulangi")
    else:
        butuh = (batas - total) / bobot
        if butuh <= 0:
            print("Indeks", target, "sudah pasti tercapai")
            riwayat.append("Target " + target + " Kimia Dasar I : sudah pasti tercapai")
        elif butuh <= 100:
            hasil = int(butuh)
            if hasil < butuh - 0.000001:
                hasil += 1
            print("Untuk mendapat indeks", target, "nilai", nama_kosong, "anda harus minimal", hasil)
            riwayat.append("Target " + target + " Kimia Dasar I : nilai " + nama_kosong + " minimal " + str(hasil))
        else:
            print("Nilai anda tidak mencukupi untuk indeks", target)
            riwayat.append("Target " + target + " Kimia Dasar I : tidak dapat dicapai")
    return
# Fungsi target nilai Berpikir Komputasional
def target_berpikir_komputasional():
    # Kamus
    # target, nama_kosong : String
    # UTS, projek1, projek2, kuis, praktikum, tugas_kelas : String
    # kosong, hasil, i : int
    # batas, total, bobot, butuh : float

    # Algoritma
    print("======== Berpikir Komputasional (Target Nilai) ========")
    target = input("Indeks yang dituju (A/AB/B/BC/C/D/E): ").upper()
    batas = -1
    for i in range(len(daftar_indeks)):
        if target == daftar_indeks[i]:
            batas = batas_jenis1[i]
    if batas == -1:
        print("Indeks yang dipilih tidak valid")
        return

    print("Kosongkan (tekan Enter) untuk SATU nilai yang dicari")
    UTS = input("Masukkan nilai UTS = ")
    projek1 = input("Masukkan nilai Projek I = ")
    projek2 = input("Masukkan nilai Projek II = ")
    kuis = input("Masukkan nilai kuis = ")
    praktikum = input("Masukkan nilai praktikum = ")
    tugas_kelas = input("Masukkan nilai tugas kelas = ")

    kosong = 0
    total = 0
    bobot = 0
    nama_kosong = ""
    if UTS == "":
        kosong += 1
        bobot = 0.35
        nama_kosong = "UTS"
    else:
        total += float(UTS) * 0.35
    if projek1 == "":
        kosong += 1
        bobot = 0.25
        nama_kosong = "Projek I"
    else:
        total += float(projek1) * 0.25
    if projek2 == "":
        kosong += 1
        bobot = 0.25
        nama_kosong = "Projek II"
    else:
        total += float(projek2) * 0.25
    if kuis == "":
        kosong += 1
        bobot = 0.05
        nama_kosong = "kuis"
    else:
        total += float(kuis) * 0.05
    if praktikum == "":
        kosong += 1
        bobot = 0.1
        nama_kosong = "praktikum"
    else:
        total += float(praktikum) * 0.1
    if tugas_kelas == "":
        kosong += 1
        bobot = 0.025
        nama_kosong = "tugas kelas"
    else:
        total += float(tugas_kelas) * 0.025

    if kosong != 1:
        print("Kosongkan tepat satu nilai saja, silahkan ulangi")
    else:
        butuh = (batas - total) / bobot
        if butuh <= 0:
            print("Indeks", target, "sudah pasti tercapai")
            riwayat.append("Target " + target + " Berpikir Komputasional : sudah pasti tercapai")
        elif butuh <= 100:
            hasil = int(butuh)
            if hasil < butuh - 0.000001:
                hasil += 1
            print("Untuk mendapat indeks", target, "nilai", nama_kosong, "anda harus minimal", hasil)
            riwayat.append("Target " + target + " Berpikir Komputasional : nilai " + nama_kosong + " minimal " + str(hasil))
        else:
            print("Nilai anda tidak mencukupi untuk indeks", target)
            riwayat.append("Target " + target + " Berpikir Komputasional : tidak dapat dicapai")
    return
# Fungsi target nilai Pengantar Prinsip Berkelanjutan
def target_berkelanjutan():
    # Kamus
    # target, nama_kosong : String
    # kuis, tugas_kelompok, UTS, laporan, media : String
    # kosong, hasil, i : int
    # batas, total, bobot, butuh : float

    # Algoritma
    print("======== Pengantar Prinsip Berkelanjutan (Target Nilai) ========")
    target = input("Indeks yang dituju (A/AB/B/BC/C/D/E): ").upper()
    batas = -1
    for i in range(len(daftar_indeks)):
        if target == daftar_indeks[i]:
            batas = batas_jenis1[i]
    if batas == -1:
        print("Indeks yang dipilih tidak valid")
        return

    print("Kosongkan (tekan Enter) untuk SATU nilai yang dicari")
    kuis = input("Masukkan nilai kuis online = ")
    tugas_kelompok = input("Masukkan nilai tugas kelas berkelompok = ")
    UTS = input("Masukkan nilai UTS = ")
    laporan = input("Masukkan nilai activity reports = ")
    media = input("Masukkan nilai popular media = ")

    kosong = 0
    total = 0
    bobot = 0
    nama_kosong = ""
    if kuis == "":
        kosong += 1
        bobot = 0.1
        nama_kosong = "kuis online"
    else:
        total += float(kuis) * 0.1
    if tugas_kelompok == "":
        kosong += 1
        bobot = 0.1
        nama_kosong = "tugas kelas berkelompok"
    else:
        total += float(tugas_kelompok) * 0.1
    if UTS == "":
        kosong += 1
        bobot = 0.3
        nama_kosong = "UTS"
    else:
        total += float(UTS) * 0.3
    if laporan == "":
        kosong += 1
        bobot = 0.35
        nama_kosong = "activity reports"
    else:
        total += float(laporan) * 0.35
    if media == "":
        kosong += 1
        bobot = 0.15
        nama_kosong = "popular media"
    else:
        total += float(media) * 0.15

    if kosong != 1:
        print("Kosongkan tepat satu nilai saja, silahkan ulangi")
    else:
        butuh = (batas - total) / bobot
        if butuh <= 0:
            print("Indeks", target, "sudah pasti tercapai")
            riwayat.append("Target " + target + " Pengantar Prinsip Berkelanjutan : sudah pasti tercapai")
        elif butuh <= 100:
            hasil = int(butuh)
            if hasil < butuh - 0.000001:
                hasil += 1
            print("Untuk mendapat indeks", target, "nilai", nama_kosong, "anda harus minimal", hasil)
            riwayat.append("Target " + target + " Pengantar Prinsip Berkelanjutan : nilai " + nama_kosong + " minimal " + str(hasil))
        else:
            print("Nilai anda tidak mencukupi untuk indeks", target)
            riwayat.append("Target " + target + " Pengantar Prinsip Berkelanjutan : tidak dapat dicapai")
    return
# Fungsi menampilkan menu kalkulator
def menu_kalkulator():
    # Algoritma
    print()
    print("======== Menu Kalkulator ========")
    print("Pilihan Mata Kuliah yang Tersedia:")
    print("1. Matematika I")
    print("2. Fisika Dasar I")
    print("3. Kimia Dasar I")
    print("4. Berpikir Komputasional")
    print("5. Pengantar Prinsip Berkelanjutan")
    print("6. Kembali ke Menu Utama")
    return
# Fungsi mode pertama
def mode_1():
    # Kamus
    # pilihan : String
    
    # Algoritma
    menu_kalkulator()
    pilihan = str(input("Mata Kuliah yang dipilih (1-6): "))
    
    if pilihan == "1":
        matematika()
    elif pilihan == "2":
        fisika()
    elif pilihan == "3":
        kimia()
    elif pilihan == "4":
        berpikir_komputasional()
    elif pilihan == "5":
        berkelanjutan()
    elif pilihan == "6":
        print("Kembali ke Menu Utama")
    else:
        print("Mata Kuliah yang dipilih tidak valid, silahkan pilih Mata Kuliah yang disediakan")
    return
# Fungsi mode kedua
def mode_2():
    # Kamus
    # pilihan : String

    # Algoritma
    menu_kalkulator()
    pilihan = str(input("Mata Kuliah yang dipilih (1-6): "))

    if pilihan == "1":
        target_matematika()
    elif pilihan == "2":
        target_fisika()
    elif pilihan == "3":
        target_kimia()
    elif pilihan == "4":
        target_berpikir_komputasional()
    elif pilihan == "5":
        target_berkelanjutan()
    elif pilihan == "6":
        print("Kembali ke Menu Utama")
    else:
        print("Mata Kuliah yang dipilih tidak valid, silahkan pilih Mata Kuliah yang disediakan")
    return

# Program Utama
berjalan = True

while berjalan:
    menu_utama()
    pilihan = str(input("Mode yang dipilih (1-4): "))
    
    if pilihan == "1":
        mode_1()
    elif pilihan == "2":
        mode_2()
    elif pilihan == "3":
        lihat_riwayat()
    elif pilihan == "4":
        print("Terima kasih telah menggunakan Kalkulator Nilai Akhir")
        berjalan = False
    else:
        print("Mode yang dipilih tidak valid, silahkan pilih Mode yang disediakan")