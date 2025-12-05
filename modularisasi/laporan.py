from database import inventaris

def tampilkan_laporan():
    print("\n=== LAPORAN INVENTARIS LAB KOMPUTER ===")
    for item in inventaris:
        print(f"- {item['nama']} : {item['jumlah']} unit")
    print("========================================\n")