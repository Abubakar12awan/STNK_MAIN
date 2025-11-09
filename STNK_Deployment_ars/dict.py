CITIES = [
    "Banda Aceh", "Medan", "Padang", "Pekanbaru", "Jambi", "Palembang", "Bengkulu", "Bandar Lampung",
    "Serang", "Jakarta", "Bandung", "Cirebon", "Semarang", "Yogyakarta", "Surakarta", "Surabaya",
    "Malang", "Mataram", "Kupang", "Pontianak", "Singkawang", "Banjarmasin", "Banjarbaru", "Palangkaraya",
    "Balikpapan", "Samarinda", "Bontang", "Makassar", "Parepare", "Manado", "Bitung", "Ambon", "Jayapura",
    "Sorong", "Ternate", "Tidore", "Denpasar", "Bali", "Batam", "Batu", "Bau-Bau", "Bekasi", "Bima", "Binjai",
    "Blitar", "Bogor", "Bukittinggi", "Cilegon", "Cimahi", "Depok", "Dumai", "Gorontalo", "Gunungsitoli",
    "Kediri", "Kendari", "Kotamobagu", "Langsa", "Lhokseumawe", "Lubuklinggau", "Madiun", "Magelang", "Metro",
    "Mojokerto", "Padang Sidempuan", "Pagar Alam", "Palopo", "Palu", "Pangkal Pinang", "Pare Pare", "Pasuruan",
    "Payakumbuh", "Pekalongan", "Pematang Siantar", "Prabumulih", "Probolinggo", "Purwakarta", "Salatiga", 
    "Sukabumi", "South Tangerang", "Tangerang", "Tanjung Balai", "Tanjungpinang", "Tarakan", "Tasikmalaya",
    "Tebing Tinggi", "Tegal", "Tomohon", "Sabang", "Singaraja", "Pangkalpinang", "Tangerang Selatan", 
    "Sibolga", "Tanjungbalai", "Manokwari", "Mamuju", "Banyuwangi", "Jember", "Sidoarjo", "Pematangsiantar",
    "Kota Depok", "CIBINONG", "Cinere", "Kota Bekasi", "SURAKARTA", "Serpong", "Kuningan", "TA",
    "Banda Aceh", "Aceh", "Medan", "MDN", "Padang", "PDG", "Pekanbaru", "PKU", "Jambi", "JMB", "Palembang", "PLG",
    "Bengkulu", "BKL", "Bandar Lampung", "BL", "Serang", "SRG", "Jakarta", "JKT", "Bandung", "BDG", "Cirebon", "CBN",
    "Semarang", "SMG", "Yogyakarta", "YOG", "Surakarta", "Solo", "Surabaya", "SBY", "Malang", "MLG", "Mataram", "MTR",
    "Kupang", "KPG", "Pontianak", "PNK", "Singkawang", "SKW", "Banjarmasin", "BJM", "Banjarbaru", "BBR", "Palangkaraya", "PKY",
    "Balikpapan", "BPP", "Samarinda", "SMD", "Bontang", "BNT", "Makassar", "MKS", "Parepare", "PRP", "Manado", "MND",
    "Bitung", "BTG", "Ambon", "ABN", "Jayapura", "JYP", "Sorong", "SRG", "Ternate", "TTS", "Tidore", "TDR", "Denpasar", "DPS",
    "Bali", "BLI", "Batam", "BTM", "Batu", "BTU", "Bau-Bau", "BBW", "Bekasi", "BKS", "Bima", "BMA", "Binjai", "BJ", "Blitar", "BTR",
    "Bogor", "BGR", "Bukittinggi", "BKT", "Cilegon", "CLG", "Cimahi", "CMI", "Depok", "DPK", "Dumai", "DMI", "Gorontalo", "GTO",
    "Gunungsitoli","GSI","Kediri", "KDR", "Kendari", "KDI", "Kotamobagu", "KB", "Langsa", "LSA", "Lhokseumawe", "LSW", "Lubuklinggau", "LLG",
    "Madiun", "MDN", "Magelang", "MGL", "Metro", "MTR", "Mojokerto", "MJK", "Padang Sidempuan", "PSS", "Pagar Alam", "PA", "Palopo", "PLP",
    "Palu", "PLU", "Pangkal Pinang", "PP", "Pare Pare", "PPR", "Pasuruan", "PSR", "Payakumbuh", "PYK", "Pekalongan", "PKL", "Pematang Siantar","PSI",
    "Prabumulih", "PBM", "Probolinggo", "PBL", "Purwakarta", "PWK", "Salatiga","SLT","Sukabumi","SBM","South Tangerang", "STG","Tangerang","TGR",
    "Tanjung Balai", "TBG", "Tanjungpinang", "TP", "Tarakan", "TRK", "Tasikmalaya","TSK","Tebing Tinggi","TBT","Tegal","TGL","Tomohon","TMH",
    "Sabang","SAB","Singaraja","SGJ","Pangkalpinang","PP","Tangerang Selatan","TS","Sibolga","SIB","Tanjungbalai","TJB","Manokwari","MWR",
    "Mamuju","MJU","Banyuwangi","BW","Jember","JMB","Sidoarjo","SDJ","Pematangsiantar","PSI","Kota Depok","KDEP","CIBINONG","CBG","Cinere","CNE",
    "Kota Bekasi","KBK","SURAKARTA","SOK","Serpong","SPR","Kuningan","KUN","TA"
]

def getcities():
    return CITIES

FUEL_TYPES = [
    "BENSIN",       # Gasoline/Petrol
    "SOLAR",        # Diesel
    "GAS",          # Compressed Natural Gas (CNG)
    "LISTRIK",      # Electric
    "HYBRID",       # Hybrid (Gasoline + Electric)
    "PLUG-IN HYBRID", # Plug-in Hybrid
    "BIO DIESEL",   # Biodiesel
    "ETHANOL",      # Ethanol fuel
    "LPG",          # Liquefied Petroleum Gas
    "HIDROGEN",     # Hydrogen fuel cell
    "BENSIN PREMIUM", # Premium gasoline (lower octane)
    "BENSIN PERTAMAX", # Higher octane gasoline
    "BENSIN PERTALITE", # Lower octane gasoline
    "SOLAR BIOSOLAR", # Biodiesel blend
    "GASOLINE",     # English equivalent
    "DIESEL",       # English equivalent
    "ELECTRIC",     # English equivalent
    "CNG",          # Compressed Natural Gas
    "BIOGAS",       # Biogas
]
def getfuletype():
    return FUEL_TYPES
COLORS = [
    "PUTIH", "HITAM", "MERAH", "BIRU", "HIJAU", "KUNING", "COKLAT", "ORANYE", 
    "UNGU", "ABU-ABU", "SILVER", "EMAS", "PINK", "MAROON", "NAVY", "TOSKA",
    "KREM", "BURGUNDY", "BEIGE", "ZAMRUD", "TITANIUM", "BRONZE", "PLATINUM",
    "KHAKI", "LAVENDER", "FUCHSIA", "TURQUOISE", "MAGENTA", "LILAC", "TEAL",
    "SALMON", "OLIVE", "CORAL", "INDIGO", "PERAK", "PERUNGGU", "KUNING EMAS",
    "BIRU DONGKER", "MERAH MARUN", "HIJAU TOSKA", "BIRU LAUT", "MERAH MUDA",
    "ABU", "ABUABU", "ABU ABU", "SILPER", "SILFER", "SIVER", "SLIVER",
    "EMAS", "EMASS", "GOLD", "KUNINGAN", "PERAK", "PERAKK", "SILVER",
    "COKLAT", "COKELAT", "COKLA", "COKLET", "CHOCOLATE", "COKLAT TUA",
    "MERAH", "MERAHH", "MARAH", "MERAH MUDA", "PINK", "PINKK", "PINK MUDA",
    "BIRU", "BIRUU", "BLUE", "BIRU DONKER", "BIRU LAUT", "BIRU TUA",
    "HIJAU", "HIJAUU", "GREEN", "HIJAU TOSKA", "HIJAU MUDA", "HIJAU TUA",
    "KUNING", "KUNINGG", "YELLOW", "KUNING EMAS", "KUNING MUDA", "KUNING TUA",
    "UNGU", "UNGUU", "PURPLE", "UNGU MUDA", "UNGU TUA", "LAVENDER",
    "ORANYE", "ORANGE", "ORANJE", "JINGGA", "ORANYE MUDA", "ORANYE TUA",
    "ABU-ABU", "GRAY", "GREY", "ABU", "ABUABU", "SILVER", "METALLIC",
    "TOSKA", "TURQUOISE", "TOSKA MUDA", "TOSKA TUA", "AQUA",
    "ZAMRUD", "EMERALD", "HIJAU ZAMRUD", "ZAMRUD TUA",
    "MAROON", "MAROONN", "MERAH MARUN", "MARUN", "BURGUNDY",
    "KHAKI", "KAKI", "KHAKHI", "TAN", "BEIGE",
    "TITANIUM", "TITAN", "TITANIUM GREY", "METALIK",
    "PLATINUM", "PLATINA", "PLATIN", "PLATINUM GREY","COKLAT HITAM"
]
def getcolors():
    return COLORS
MONTHS = [
    # Full month names
    "Januari", "Februari", "Maret", "April", "Mei", "Juni", 
    "Juli", "Agustus", "September", "Oktober", "November", "Desember",
    
    # Short month names (3-letter abbreviations)
    "Jan", "Feb", "Mar", "Apr", "Mei", "Jun",
    "Jul", "Agu", "Agt", "Sep", "Okt", "Nov", "Des"
]
def getmonths():
    return MONTHS
OCR_MAPPING = {
    'L': '1', 'l': '1', '|': '1',  # 1 misclassifications
    'B': '8', '&': '8', '§': '8',  # 8 misclassifications
    'Z': '2', 'z': '2',            # 2 misclassifications
    'D': '0', 'd': '0', 'O': '0', 'o': '0', 'Q': '0',  # 0 misclassifications
    'b': '6', 'G': '6',            # 6 misclassifications
    'q': '9', 'g': '9',            # 9 misclassifications
    'T': '7', 't': '7',            # 7 misclassifications
    'S': '5', 's': '5',            # 5 misclassifications
    'A': '4', 'a': '4',            # 4 misclassifications
    'I': '1', 'i': '1',            # More 1 misclassifications
    'U': '0', 'u': '0',            # More 0 misclassifications
    '¢': '6', '£': '1', '¥': '4',  # Symbol misclassifications
}


def getocrmapping():
    return OCR_MAPPING
