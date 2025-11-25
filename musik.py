import sys
import time
import os

def bersihkan_layar():
    # Perintah untuk membersihkan layar terminal (Android/Linux)
    os.system('clear')

def jalankan_lirik():
    bersihkan_layar()
    
    judul = "TOR MONITOR KETUA"
    
    lirik = [
        "Sak masak nasi dalam bambu",
        "Kar bakar kayu atas batu",
        "Sa kase bye bye kisah lalu",
        "Sa kase hi hi orang baru",
        "Lapas hati capat taru",
        "Buka hati for yang baru",
        "Kubur suda masa lalu",
        "Yang berlalu so ba abu",
        "Tor monitor ketua",
        "Anggota mau lapor ketua",
        "Kondisi lagi gacor ketua",
        "Yang ini baru bilang maitua",
        "My trip mantan hancur",
        "Stop suda jangan ko atur",
        "Ko bukan lagi donatur",
        "Skakmat selesai main catur"
    ]

    # Warna Warni Terminal (ANSI Code)
    MERAH = "\033[91m"
    HIJAU = "\033[92m"
    KUNING = "\033[93m"
    BIRU = "\033[94m"
    UNGU = "\033[95m"
    CYAN = "\033[96m"
    PUTIH = "\033[97m"
    BOLD = "\033[1m"
    RESET = "\033[0m"

    warna_list = [MERAH, HIJAU, KUNING, BIRU, UNGU, CYAN]

    # Tampilkan Judul
    print(f"\n{BOLD}{KUNING}=== {judul} ==={RESET}\n")
    time.sleep(1)

    # Loop Lirik
    for i, baris in enumerate(lirik):
        warna = warna_list[i % len(warna_list)]
        
        # Cetak baris dengan efek ketik
        sys.stdout.write(warna + BOLD + ">> ") 
        for huruf in baris:
            sys.stdout.write(huruf)
            sys.stdout.flush()
            time.sleep(0.05) # Kecepatan ketik
        
        sys.stdout.write(RESET + "\n")
        time.sleep(0.4) # Jeda antar baris

    print(f"\n{HIJAU}[+] Selesai. Laporan diterima ketua!{RESET}\n")

if __name__ == "__main__":
    try:
        jalankan_lirik()
    except KeyboardInterrupt:
        print("\nKeluar...")
