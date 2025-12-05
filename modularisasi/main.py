from operasi import cari_barang, tambah_stok, kurangi_stok
from laporan import tampilkan_laporan

def main():
    print("=== SISTEM INVENTARIS LAB KOMPUTER ===")
    tampilkan_laporan()

    # Contoh operasi otomatis
    print("Menambah 5 Monitor...")
    tambah_stok("Monitor", 5)

    print("Mengurangi 3 Keyboard...")
    kurangi_stok("Keyboard", 3)

    print("\nMencari barang 'Kursi'")
    item = cari_barang("Kursi")
    if item:
        print("Ditemukan:", item)
    else:
        print("Barang tidak ditemukan")

    print("\nLaporan terbaru setelah update:")
    tampilkan_laporan()

main()