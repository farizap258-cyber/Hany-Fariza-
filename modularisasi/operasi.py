from database import inventaris

def cari_barang(nama):
    for item in inventaris:
        if item["nama"].lower() == nama.lower():
            return item
    return None

def tambah_stok(nama, jumlah):
    item = cari_barang(nama)
    if item:
        item["jumlah"] += jumlah
        return True
    return False

def kurangi_stok(nama, jumlah):
    item = cari_barang(nama)
    if item and item["jumlah"] >= jumlah:
        item["jumlah"] -= jumlah
        return True
    return False